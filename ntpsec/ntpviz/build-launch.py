#!/usr/bin/python3
"""Submit one native build; retain command output, not a second build deadline."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time


BUILD_ARGV = [
    '/usr/bin/systemd-run', '--unit=ntpviz-build.service', '--no-block',
    '--remain-after-exit', '--service-type=oneshot', '--uid=ntpviz', '--gid=ntpviz',
    '--property=MemoryAccounting=yes', '--property=CPUAccounting=yes',
    '--property=MemoryMax=1G', '--property=CPUQuota=50%',
    '--property=TasksMax=128', '--property=TimeoutStartSec=45min',
    '--property=TimeoutStopSec=15s', '--property=KillMode=control-group',
    '/usr/bin/python3', '-I', '-B', '/opt/ntpviz/build.py',
    '--source', '/var/lib/ntpviz/source.tar.gz',
    '--output', '/var/lib/ntpviz/build-release',
]


def capture(argv, records, name, timeout=30):
    """File-backed streams survive failure/timeout; a timeout is uncertain submission."""
    result = {'argv': argv, 'started_epoch': time.time(), 'rc': None,
              'timed_out': False}
    receipt = records / (name + '.json')
    with receipt.open('x') as out:
        json.dump(result, out)
    try:
        with (records / (name + '.stdout')).open('xb') as out, \
                (records / (name + '.stderr')).open('xb') as err:
            result['rc'] = subprocess.run(
                argv, stdout=out, stderr=err, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        result['timed_out'] = True
    except BaseException as error:
        result['error'] = type(error).__name__ + ': ' + str(error)
        raise
    finally:
        result['finished_epoch'] = time.time()
        receipt.write_text(json.dumps(result, indent=2) + '\n')
    return result


def launch(records):
    if os.geteuid() != 0:
        raise ValueError('native system build launch requires root')
    records = Path(records).absolute()
    if records.parent.resolve(strict=True) != records.parent:
        raise ValueError('direct existing record parent required')
    records.mkdir(mode=0o700)  # Exclusive claim; never reuse after uncertainty.
    check = capture(['/usr/bin/systemctl', 'show', 'ntpviz-build.service',
                     '--property=LoadState', '--value'], records, 'admission')
    if (check['rc'] != 0 or check['timed_out'] or
            (records / 'admission.stdout').read_text().strip() != 'not-found'):
        raise ValueError('build unit is present or admission is uncertain')
    result = capture(BUILD_ARGV, records, 'launch')
    if result['rc'] != 0 or result['timed_out']:
        raise RuntimeError('build submission failed/uncertain; reconcile, never relaunch')
    return result  # Enqueued only. Native completion and release verification are separate.


if __name__ == '__main__':
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(launch(args.records)))
