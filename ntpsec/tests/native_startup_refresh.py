"""Unprivileged rehearsal on a legacy installation. No installed writes."""
import importlib.util
import importlib._bootstrap_external as bytecode
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def health():
    return (Path('/proc/sys/kernel/random/boot_id').read_text(),
            subprocess.check_output(['systemctl', 'show', 'timeservice', '-p', 'InvocationID', '--value']),
            subprocess.check_output(['systemctl', 'is-active', 'timeservice']))


def rehearse(c, base, expected):
    before = health()
    check(before[1].strip() and before[2].strip() == b'active', 'service unavailable')
    source = Path('/var/lib/ntp-fleet/accepted.json')
    old = c.read_release(source, expected)
    check(old['hostname'] == socket.gethostname() == 'j2-svntp1', 'wrong host')
    check(set(old['helpers']) == c.BASE_HELPERS and len(old['files']) == 159, 'wrong predecessor')
    # Reproduce only previously identified interpreter caches. Never repin the host.
    caches = set()
    for name, entry in old['files'].items():
        src = c.safe_destination(name)
        dest = base / 'stage' / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        snap = c.snapshot(src)
        check(snap['uid'] == 0 and snap['type'] == entry['type'], 'owner or type drift')
        if entry['type'] == 'symlink':
            check(snap['target'] == entry['target'], 'link drift')
            dest.symlink_to(entry['target'])
            continue
        check(snap['mode'] == entry['mode'], 'mode drift')
        if snap['sha256'] != entry['sha256']:
            check(name.endswith('.cpython-313.pyc') and '/ntp/__pycache__/' in name, 'payload drift')
            py = Path(importlib.util.source_from_cache(str(src)))
            raw = c.regular_bytes(py)
            check(c.digest(raw) == old['files'][str(py)[1:]]['sha256'], 'source drift')
            generated = bytecode._code_to_timestamp_pyc(compile(raw, str(py), 'exec', dont_inherit=True),
                                                        int(py.stat().st_mtime), len(raw))
            check(c.digest(generated) == snap['sha256'], 'cache mismatch')
            caches.add(py.stem)
            entry['sha256'] = snap['sha256']
        shutil.copy(src, dest)
    check(caches == {'__init__', 'control', 'magic', 'packet', 'poly', 'util'}, 'cache set changed')
    staged = base / 'rehearsal.json'
    c.write_record(staged, old)
    result = c.refresh_cli(staged, c.digest(staged.read_bytes()), base/'candidate', include_startup=True)
    candidate = c.read_release(Path(result['release']), result['sha256'])
    additions = c.startup_additions(old)
    check(set(candidate['helpers']) == c.SHM_FLEET_HELPERS and
          set(candidate['files']) - set(old['files']) == additions and len(additions) == 9, 'inventory')
    changed = {k for k, v in candidate['files'].items() if old['files'].get(k) != v}
    check(changed == additions | {'usr/local/bin/clockmaker.py', 'usr/local/libexec/timeservice.py'}, 'scope')
    shadow = base/'shadow'
    prior = {}
    for name in sorted(changed):
        original = c.safe_destination(name)
        snap = c.snapshot(original)
        if name in additions:
            check(bool(snap) == (original.name in ('pps-startup.py', 'gpsd-pairing.py')), 'unmanaged drift')
        target = shadow/name
        target.parent.mkdir(parents=True, exist_ok=True)
        if snap:
            check(snap['type'] == 'file' and snap['uid'] == 0 and not snap['mode'] & 0o022, 'unsafe predecessor')
            shutil.copy(original, target)
            shutil.copy(target, target.with_suffix('.before'))
        prior[name] = c.snapshot(target)
        shutil.copy(base/'candidate/stage'/name, target)
        check(all(c.snapshot(target)[k] == v for k, v in candidate['files'][name].items()), 'install mismatch')
    for name, previous in prior.items():
        target = shadow/name
        if previous:
            os.replace(target.with_suffix('.before'), target)
        else:
            target.unlink()
        check(c.snapshot(target) == previous, 'restore mismatch')
    check(health() == before and c.digest(source.read_bytes()) == expected, 'service or manifest changed')
    print(json.dumps(dict(machine=os.uname().machine, helpers=len(candidate['helpers']),
                          files=len(candidate['files']), reversed=len(prior), caches=len(caches),
                          binary=candidate['files']['usr/local/libexec/shm-access-native']['sha256'],
                          installed=False)))


if __name__ == '__main__':
    check(os.getuid() != 0 and os.uname().machine == 'aarch64', 'unprivileged ARM64 required')
    spec = importlib.util.spec_from_file_location('clockmaker', Path(__file__).with_name('clockmaker.py'))
    clock = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(clock)
    with tempfile.TemporaryDirectory(dir='/tmp') as work:
        rehearse(clock, Path(work), sys.argv[1])
