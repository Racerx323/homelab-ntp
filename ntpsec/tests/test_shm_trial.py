"""Offline checks for the W-008 recovery decision and the covered capture round."""
from pathlib import Path
import runpy
import subprocess
import tempfile
import unittest
from unittest.mock import patch

OPS = Path(__file__).resolve().parents[1]/'operations'
control = runpy.run_path(str(OPS/'shm-control.py'))
trial = runpy.run_path(str(OPS/'shm-trial.py'))


class Guard(unittest.TestCase):
    def test_trial_health(self):
        def peer(index, refid, status, reach=0o377):
            return dict(associd=index, status=status,
                        variables=dict(refid=refid, jitter=.1, reach=reach,
                                       ntscookies=7 if index > 2 else -1))

        rows = [peer(1, 'NMEA', 0x931a), peer(2, 'PPS', 0x961a),
                peer(3, 'net', 0xf414), peer(4, 'net', 0xf31a), peer(5, 'net', 0xf314)]
        data = dict(system=dict(refid='PPS', leap=0, stratum=1, offset=.1), peers=rows)
        check = trial['settled']['check_health']
        for reach in (0o377, 0o376, 0o375, 222):
            rows[2]['variables']['reach'] = reach
            check(data)
        for target, changes in [(rows[1]['variables'], dict(reach=0o376)),
                                (rows[1], dict(status=0x931a)),
                                (rows[2]['variables'], dict(reach=0)),
                                (rows[2]['variables'], dict(ntscookies=0)),
                                (rows[2], dict(status=0xe414)),
                                (rows[2], dict(status=0xd414)),
                                (rows[2], dict(status=0xf314)),
                                (rows[3], dict(associd=3)),
                                (data['system'], dict(leap=3))]:
            with self.subTest(changes=changes), patch.dict(target, changes):
                with self.assertRaises(RuntimeError):
                    check(data)

    def test_expiry(self):
        start = control['start_guard']
        subprocess.run(['bash', '-n', '-c', start(3*86400, 'a'*64)], check=True)
        with self.assertRaises(ValueError):
            start(3*86400+1, 'a'*64)

    def test_timer_freshness(self):
        check = trial['deadline']['check_timers']
        for result, when, valid in [('success', 71, True), ('success', 69, False),
                                    ('failed', 99, False)]:
            def show(*args):
                return result if args[-1] == 'Result' else str(when*1000000)
            with patch.dict(check.__globals__, call=show), patch('time.monotonic', return_value=100):
                if valid:
                    check()
                else:
                    with self.assertRaises(ValueError):
                        check()

    def test_observer_lease(self):
        supervised = trial['supervised']
        with tempfile.TemporaryDirectory() as directory, patch.dict(
                supervised.__globals__, REPORT=Path(directory)), patch('time.time', return_value=100):
            receipt = Path(directory)/'feedback/seen'
            receipt.parent.mkdir()
            self.assertFalse(supervised())
            for at, valid in [(101, False), (80, True), (40, False)]:
                receipt.write_text(str(at))
                self.assertEqual(supervised(), valid)

    def test_renewal_after_fresh_observation_only(self):
        capture = trial['settled']['capture']
        with tempfile.TemporaryDirectory() as directory, patch.dict('os.environ', INVOCATION_ID='guard'):
            root = Path(directory)
            (root/'jetson.boot').write_text('b')
            boot = root/'boot'
            boot.write_text('a')
            policy = dict(operation=root.name, identities=dict(worker_boot='a', monitor_boot='b'))
            for failure in ('lost', 'healthy', 'client'):
                history = []
                def observe(*_):
                    if failure == 'client':
                        raise TimeoutError()
                    history.append('client')

                def notify(message):
                    history.append(message)
                    raise StopIteration()

                service = dict(BOOT=boot, prop=lambda _: 'same', cmd=lambda *a, **k: '{}')
                coverage = iter((True, failure != 'lost'))
                with patch.dict(capture.__globals__, ROOT=root, service=service,
                                check_health=lambda _: None, client=dict(observe=observe)), \
                        patch('time.time', return_value=100):
                    with self.assertRaises(dict(client=TimeoutError, lost=RuntimeError,
                                                healthy=StopIteration)[failure]):
                        capture(policy, 'same', 3*86400, coverage.__next__,
                                lambda row: history.append(row['phase']), notify)
                self.assertEqual(history, {'healthy':['client', 'capture', b'WATCHDOG=1'],
                                           'lost':['client'], 'client':[]}[failure])


if __name__ == '__main__':
    unittest.main()
