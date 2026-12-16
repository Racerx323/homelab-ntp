"""M8 UART1 rate transitions and epoch checks, independent of transport."""

from datetime import datetime, timezone
from struct import unpack_from

MESSAGES = ('NAV-PVT', 'GGA', 'GLL', 'GSA', 'GSV', 'RMC', 'VTG')
SELECTORS = (b'\x01\x07',) + tuple(bytes((240, n)) for n in range(6))
CFG_MSG = b'\x06\x01'
ACK = b'\x05\x01'


def frame(header, body):
    data = header + len(body).to_bytes(2, 'little') + body
    a = b = 0
    for value in data:
        a = (a + value) & 255
        b = (b + a) & 255
    return b'\xb5\x62' + data + bytes((a, b))


def inspect_capture(raw, expected=None):
    """Check one completed exchange. A setter requires ACK, a poll requires data."""
    if len(raw) > 65536:
        raise ValueError('capture exceeds byte limit')
    pos = 0
    ack = data = False
    pvt = []
    while pos < len(raw):
        start = raw.find(b'\xb5\x62', pos)
        if start < 0:
            if raw.endswith(b'\xb5'):
                raise ValueError('incomplete sync')
            break
        header = raw[start+2:start+4]
        size = int.from_bytes(raw[start+4:start+6], 'little')
        pos = start + size + 8
        body = raw[start+6:pos-2]
        if pos > len(raw) or raw[start:pos] != frame(header, body):
            raise ValueError(f'incomplete or corrupt frame at {start}')
        if header == SELECTORS[0] and size == 92:
            pvt.append(body)
        elif header == ACK and body == CFG_MSG and not ack:
            ack = True
        elif header == CFG_MSG and size == 8 and body == expected and not data:
            data = True
        else:
            raise ValueError(f'unexpected or duplicate {header.hex()} at {start}, '
                             f'expected {expected!r}, observed {body[:8].hex()}')
    if not (ack if expected is None else data):
        raise ValueError(f'missing response for {expected!r}')
    return pvt


def profile(step):
    """Full six-port vectors from the reviewed .51 schedule after step 0..7."""
    if type(step) is not int or step not in range(8):
        raise ValueError('unknown transition')
    result = {}
    for index, name in enumerate(MESSAGES):
        ports = bytearray(6) if not index else bytearray((1, 1, 0, 1, 1, 0))
        ports[1] = int(step > 0) if not index else int(index >= step)
        result[name] = SELECTORS[index] + ports
    return result


def reconcile(observed, before, intended):
    """After uncertain delivery, accept only the last confirmed or intended state."""
    if abs(before - intended) == 1:
        for step in (before, intended):
            if observed == profile(step):
                return step
    raise ValueError('unexpected state after uncertain write')


def transition(observed, before, after, *, resolved=False, nmea_restored=False):
    """Derive one current-port frame from independently read full vectors."""
    if observed != profile(before) or abs(after - before) != 1:
        raise ValueError('profile drift or nonadjacent transition')
    target = profile(after)
    if after > before and before and resolved is not True:
        raise ValueError('need fresh resolved NAV-PVT before suppression')
    if not after and nmea_restored is not True:
        raise ValueError('verify NMEA traffic before disabling NAV-PVT')
    name = MESSAGES[min(before, after)]
    body = target[name]
    return name, frame(CFG_MSG, body[:2] + body[3:4])


def recover(io, admission, before, intended):
    """Offline recovery contract. The caller supplies protected intent and fresh I/O."""
    required = {'boot', 'device', 'MON-VER', 'CFG-PRT', 'CFG-RATE', 'CFG-TP5',
                'CFG-GNSS', 'CFG-NMEA'}
    if set(admission) != required or not all(admission.values()):
        raise ValueError('incomplete admission')

    def read():
        guard, observed = io.snapshot()
        if guard != admission:
            raise ValueError('boot, device or protected block changed')
        return observed

    observed = read()
    step = reconcile(observed, before, intended)
    if intended < before and step == before:
        raise ValueError('unconfirmed restore did not advance, hold without replay')
    while step:
        name, packet = transition(observed, step, step - 1,
                                  nmea_restored=step == 1 and io.active_nmea())
        io.intent(step, step - 1, name, packet)
        try:
            inspect_capture(io.exchange(packet))
        except TimeoutError as exc:
            io.uncertain(name, str(exc))
            # An absent ACK alone cannot tell us whether the inverse took effect.
            observed = read()
            if reconcile(observed, step, step - 1) == step:
                raise ValueError(f'{name}: no progress, hold without replay') from exc
            step -= 1
            continue
        except (OSError, ValueError) as exc:
            # Never repeat a setter after uncertain delivery.
            io.uncertain(name, str(exc))
            raise
        observed = read()
        if observed != profile(step - 1):
            raise ValueError(f'{name}: restore readback mismatch at step {step}')
        step -= 1
    if io.active_nmea() is not True:
        raise ValueError('restored NMEA traffic unverified')
    return observed


NS = 1_000_000_000


def check_continuity(second, tow, nano, previous):
    """Check relative phase against the preceding validated NAV-PVT epoch."""
    week_ms = 604_800_000
    if not 0 <= tow < week_ms or nano % 1_000_000 == 500_000:
        raise ValueError(f'invalid iTOW or ambiguous rounding: utc={second} itow={tow} nano={nano}')
    if previous is None:
        return
    # Round each signed fraction independently, never the difference.
    expected = 1000 + (nano + 500_000) // 1_000_000 - (previous['nano'] + 500_000) // 1_000_000
    observed = (tow - previous['itow']) % week_ms
    if second != previous['utc'] + 1 or observed != expected or not 999 <= observed <= 1001:
        raise ValueError(
            f"iTOW discontinuity: previous utc={previous['utc']} itow={previous['itow']} "
            f"nano={previous['nano']} current utc={second} itow={tow} nano={nano} "
            f"expected_ms={expected} observed_ms={observed}")


def epoch(second, records, *, settled, selected, previous=None):
    """Evaluate one complete UTC bucket. Records carry local arrival timestamps in ns."""
    if type(second) is not int or settled is not True or selected is not True:
        raise ValueError('startup, transition or unverified PPS selection')
    return join_epoch(second, records, previous)


def join_epoch(second, records, previous=None):
    """Receiver evidence only. This cannot establish convergence or PPS selection."""
    sources = {'NAV-PVT': ('/dev/serial0', None), 'TOFF': ('/dev/serial0', 'NTP0'),
               'PPS': ('/dev/pps0', 'NTP2')}
    rows = {}
    for row in records:
        kind = row['class']
        if kind not in sources or kind in rows:
            raise ValueError('unexpected or duplicate epoch record')
        if (row.get('device'), row.get('shm')) != sources[kind]:
            raise ValueError(f'{kind}: source mismatch')
        rows[kind] = row
    if rows.keys() != sources.keys():
        raise ValueError('incomplete epoch')
    raw = rows['NAV-PVT']['frame']
    body = raw[6:-2]
    if len(body) != 92 or raw != frame(SELECTORS[0], body):
        raise ValueError('bad NAV-PVT frame')
    tow, year, month, day, hour, minute, sec, valid, accuracy, nano, fix, flags = unpack_from(
        '<IH6BIiBB', body)
    if valid & 7 != 7 or fix not in (2, 3, 4, 5) or not flags & 1:
        raise ValueError('unresolved UTC or invalid fix')
    utc = datetime(year, month, day, hour, minute, sec, tzinfo=timezone.utc)
    if int(utc.timestamp()) != second or abs(nano) >= NS // 2:
        raise ValueError('UTC mismatch or ambiguous fractional second')
    check_continuity(second, tow, nano, previous)
    for kind in ('PPS', 'TOFF'):
        row = rows[kind]
        for key in ('real_sec', 'real_nsec', 'clock_sec', 'clock_nsec'):
            if type(row.get(key)) is not int or (key.endswith('nsec') and not 0 <= row[key] < NS):
                raise ValueError(f'{kind}: invalid {key}')
        real = row['real_sec'] * NS + row['real_nsec']
        clock = row['clock_sec'] * NS + row['clock_nsec']
        if abs(real - second * NS) >= NS // 2 or abs(clock - real) >= NS // 2:
            raise ValueError(f'{kind}: mismatched epoch')
        if type(row.get('arrival_ns')) is not int or row['arrival_ns'] < clock:
            raise ValueError(f'{kind}: arrival before timestamp')
    pulse = rows['PPS']['clock_sec'] * NS + rows['PPS']['clock_nsec']
    for kind, row in rows.items():
        if type(row.get('arrival_ns')) is not int or not 0 <= row['arrival_ns'] - pulse < NS:
            raise ValueError(f'{kind}: stale or missing arrival')
    return {'utc': second, 'itow': tow, 'tAcc_ns': accuracy, 'nano': nano, 'fix': fix,
            'valid': valid, 'flags': flags}
