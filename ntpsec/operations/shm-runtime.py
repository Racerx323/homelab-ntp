"""One-operation volatile service override. No modifications to installed inputs."""
import os
from pathlib import Path
import re
import subprocess


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


class Runtime:
    def __init__(self, root, user=False):
        self.root = root
        self.user = user
        self.manager = ['--user'] if user else []
        if user:
            require(os.geteuid() != 0 and re.fullmatch('w008check[a-z0-9_]+', root.name), 'fixture')
            base = Path(os.environ['XDG_RUNTIME_DIR'])/'systemd/user'
            self.unit = root.name + '.service'
            self.paths = [root/'zero'/name for name in ('ntp.conf', 'pps-startup.py')]
        else:
            require(os.geteuid() == 0 and os.uname().nodename == 'j2-svntp1' and
                    root.parent == Path('/run') and re.fullmatch('W008-[a-zA-Z0-9]{8}', root.name),
                    'target')
            base = Path('/run/systemd/system')
            self.unit = 'timeservice.service'
            self.paths = [Path('/etc/ntp.conf'), Path('/usr/local/libexec/pps-startup.py')]
        require(root.resolve() == root and root.stat().st_uid == os.geteuid()
                and not root.stat().st_mode & 0o077, 'private directory')
        self.base = base
        self.directory = base/(self.unit + '.d')
        self.override = self.directory/(root.name + '.conf')
        self.content = '[Service]\nRestart=no\n' + ''.join(
            f'BindReadOnlyPaths={root}/corrected/{p.name}:{p}\n' for p in self.paths)

    def ctl(self, *args):
        return subprocess.check_output(['systemctl', *self.manager, *args],
                                       text=True, timeout=45).strip()

    def prop(self, name):
        return self.ctl('show', self.unit, '--value', '-p', name)

    def verify(self, corrected):
        expected = str(self.override) if corrected else ''
        require(self.prop('DropInPaths') == expected and self.prop('NeedDaemonReload') == 'no'
                and self.prop('ActiveState') == 'active', 'effective service')
        invocation = self.prop('InvocationID')
        pid = int(self.prop('MainPID'))
        require(pid > 1 and invocation, 'missing process')
        for target in self.paths:
            baseline = (self.root/'zero'/target.name).read_bytes()
            trial = (self.root/'corrected'/target.name).read_bytes()
            effective = Path(f'/proc/{pid}/root')/target.relative_to('/')
            require(baseline != trial and target.read_bytes() == baseline and
                    effective.read_bytes() == (trial if corrected else baseline), 'mount mismatch')
        require(invocation == self.prop('InvocationID'), 'restart during verification')
        return invocation

    def activate(self, before):
        require(self.verify(False) == before, 'changed service')
        self.directory.mkdir(mode=0o755)
        temp = self.root/'pending'
        with temp.open('x') as stream:
            stream.write(self.content)
        temp.chmod(0o644)
        # Same filesystem. Never replace another operation's file.
        os.link(temp, self.override)
        self.ctl('daemon-reload')
        require(self.prop('DropInPaths') == str(self.override) and
                self.prop('InvocationID') == before, 'unexpected drop-in')
        self.ctl('restart', self.unit)
        current = self.verify(True)
        require(current != before, 'no trial restart')
        return current

    def restore(self):
        if os.path.lexists(self.override):
            require(not self.override.is_symlink() and self.override.read_text() == self.content
                    and os.path.samefile(self.override, self.root/'pending'), 'override drift')
            self.override.unlink()
            self.directory.rmdir()
        elif not (self.root/'pending').exists():
            # Before exposure. Do not restart an unrelated healthy service.
            return self.verify(False)
        self.ctl('daemon-reload')
        require(not self.prop('DropInPaths'), 'unexpected override')
        old = self.prop('InvocationID')
        self.ctl('restart', self.unit)
        current = self.verify(False)
        require(current != old, 'no zero restart')
        return current
