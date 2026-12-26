"""Disposable workstation user manager qualification. Never target a system service."""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve()
Runtime = runpy.run_path(str(HERE.parents[1]/'operations/shm-runtime.py'))['Runtime']
PY = ['/usr/bin/python3', '-IB', str(HERE)]


def exercise(case):
    with tempfile.TemporaryDirectory(dir=os.environ['XDG_RUNTIME_DIR'], prefix='w008check') as tmp:
        root = Path(tmp)
        rt = Runtime(root, user=True)
        for kind in ('zero', 'corrected'):
            (root/kind).mkdir()
            for target in rt.paths:
                (root/kind/target.name).write_text(kind)
        unit = rt.base/rt.unit
        rt.base.mkdir(parents=True, exist_ok=True)
        with unit.open('x') as stream:
            stream.write('[Service]\nPrivateUsers=yes\nExecStart=/usr/bin/sleep 180\n')
        guard = root.name+'-guard'
        try:
            subprocess.run(['systemd-analyze', '--user', 'verify', str(unit)], check=True, timeout=20)
            rt.ctl('daemon-reload')
            rt.ctl('start', rt.unit)
            before = rt.verify(False)
            result = subprocess.run(['systemd-run', '--user', '--collect', '--wait',
                '--unit='+guard, '-p', 'WatchdogSec=3s', '-p', 'WatchdogSignal=SIGKILL',
                '-p', 'RuntimeMaxSec='+('2s' if case=='timeout' else '12s'),
                '-p', 'TimeoutStopSec=65s', '-p', 'ExecStopPost='+' '.join(PY+['restore',tmp]),
                *PY, 'activate', tmp], timeout=95)
            evidence = (root/'restored').read_text().split()
            print(case, result.returncode, evidence[0], flush=True)
            assert result.returncode and evidence == [case, rt.verify(False)]
            assert len({before, (root/'trial').read_text(), evidence[1]}) == 3
        finally:
            if rt.ctl('show', guard, '-p', 'LoadState', '--value') == 'loaded':
                rt.ctl('stop', guard)
            rt.ctl('stop', rt.unit)
            if rt.override.exists() and rt.override.read_text() == rt.content:
                rt.override.unlink()
            if rt.directory.exists():
                rt.directory.rmdir()
            unit.unlink()
            rt.ctl('daemon-reload')


if __name__ == '__main__':
    if len(sys.argv) == 1:
        for test in ('timeout','watchdog'):
            exercise(test)
    else:
        action, directory = sys.argv[1:]
        path = Path(directory)
        runtime = Runtime(path, user=True)
        if action == 'activate':
            (path/'trial').write_text(runtime.activate(runtime.verify(False)))
            time.sleep(20)
        elif action == 'restore':
            (path/'restored').write_text(os.environ['SERVICE_RESULT']+' '+runtime.restore())
