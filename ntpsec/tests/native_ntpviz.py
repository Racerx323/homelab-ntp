#!/usr/bin/python3
"""Explicit local user-systemd or disposable-container qualification modes."""
import os
import json
import sys
import tarfile
import configparser
from pathlib import Path
import shutil
import ssl
import subprocess as sp
import time
import urllib.error
import urllib.request
import importlib.util
import tempfile
import uuid


def run(*args, ok=True):
    result = sp.run(args, stdout=sp.PIPE, stderr=sp.PIPE, timeout=30)
    if ok and result.returncode:
        raise RuntimeError((args, result.returncode, result.stderr.decode()[-4096:]))
    return result


def build_launch():
    """Local user-systemd only: launch/completion semantics, not target capacity."""
    spec = importlib.util.spec_from_file_location(
        'build_launch', Path(__file__).parents[1]/'ntpviz/build-launch.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    run('systemctl', '--user', 'show', '--property=Version')
    with tempfile.TemporaryDirectory(prefix='ntpviz-build-control-') as tmp:
        records = Path(tmp)
        for case in ['success', 'failure', 'timeout']:
            unit = 'ntpviz-qual-' + uuid.uuid4().hex + '.service'
            release = records/(case+'.release')
            code = ('import pathlib,sys,time; print("before",flush=True); '
                    'print("diagnostic",file=sys.stderr,flush=True); ')
            if case == 'success':
                code += (f'p=pathlib.Path({str(release)!r})\n'
                         'while not p.exists(): time.sleep(.05)\n')
            elif case == 'failure': code += 'sys.exit(7)'
            else: code += 'time.sleep(10)'
            boundary = module.BUILD_ARGV.index('/usr/bin/python3')
            command = [arg for arg in module.BUILD_ARGV[:boundary]
                       if not arg.startswith(('--uid=', '--gid=', '--unit=',
                                              '--property=TimeoutStartSec='))]
            command += ['--user', '--unit='+unit,
                        '--property=TimeoutStartSec='+('10s' if case=='success' else '1s'),
                        sys.executable, '-c', code]
            try:
                result = module.capture(command, records, case)
                assert result['rc'] == 0 and not result['timed_out'], result
                def state():
                    output = run('systemctl', '--user', 'show', unit,
                                 '-p', 'ActiveState', '-p', 'SubState', '-p', 'Result',
                                 '-p', 'ExecMainStatus', '-p', 'ExecMainCode').stdout.decode()
                    return dict(line.split('=', 1) for line in output.splitlines())
                if case == 'success':
                    assert state()['ActiveState'] == 'activating'
                    release.touch()  # Launch returned while the actual process still waited.
                deadline = time.monotonic()+20
                while True:
                    observed = state()
                    if observed['ActiveState'] in ['active', 'failed']: break
                    if time.monotonic() >= deadline: raise TimeoutError(observed)
                    time.sleep(.1)
                journal = run('journalctl', '--user', '-u', unit, '--no-pager',
                              '--output=cat').stdout.decode()
                print(json.dumps({'case':case, 'state':observed, 'journal':journal}),flush=True)
                assert 'before' in journal and 'diagnostic' in journal
                if case == 'success':
                    assert observed == dict(ActiveState='active', SubState='exited',
                                            Result='success', ExecMainStatus='0', ExecMainCode='1')
                    assert state()==observed  # Successful result stays available until cleanup.
                elif case == 'failure':
                    assert observed['Result']=='exit-code' and observed['ExecMainStatus']=='7'
                else: assert observed['Result']=='timeout'
            finally:
                run('systemctl','--user','stop',unit,ok=False)
                run('systemctl','--user','reset-failed',unit,ok=False)
                remaining = run('systemctl','--user','show',unit,'-p','LoadState',
                                '--value',ok=False).stdout.decode().strip()
                assert remaining=='not-found', remaining
    print('PASS native user-systemd launch, retained completion/failure, timeout logs and cleanup',flush=True)


def timer_lifecycle():
    """Local native timers + real freshness/restoration; no rendering/capacity claim.

    Twenty-second calendar slots replace hourly slots only to bound this local
    qualification. The forced reader still uses the real 600-second cutoff.
    No SSH, production units, network, notifications or configuration are used.
    """
    import hashlib
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root/'ntpviz'))
    import recurring
    import pipeline
    version = run('systemctl', '--user', 'show', '--property=Version').stdout.decode()
    prefix = 'ntpviz-timer-qual-' + uuid.uuid4().hex
    names = {kind: prefix+'-'+kind for kind in ('spool', 'render')}
    runtime = Path(os.environ.get('XDG_RUNTIME_DIR', '/run/user/'+str(os.getuid())))
    with tempfile.TemporaryDirectory(prefix=prefix+'-') as tmp:
        directory = Path(tmp)
        events = directory/'events.jsonl'
        source, sink = directory/'current.tar', directory/'received'
        config = {'state': str(directory/'state'), 'web': str(directory/'web'),
                  'status': str(directory/'status.json')}
        for part in ('state/snapshots', 'state/summaries', 'web/releases'):
            (directory/part).mkdir(parents=True, exist_ok=True)
        # Real publication/restoration with tiny reports; no workload simulation.
        for name, previous in [('1', None), ('2', '1')]:
            generation = directory/'web/releases'/name
            for part in ('', '1', '7', '30'):
                (generation/part).mkdir(parents=True, exist_ok=True)
                (generation/part/'index.html').write_text('<!doctype html>'+name)
            recurring.atomic(generation/'status.json', dict(
                previous_generation=previous, snapshot_sha256=name.zfill(64),
                generated_epoch=time.time(), latest_input_epoch=time.time()))
        pipeline.publish(directory/'web/releases', directory/'web/releases/2',
                         directory/'web/current')
        expected = {name: hashlib.sha256((directory/'web/releases'/name/'index.html').read_bytes()).hexdigest()
                    for name in ('1', '2')}
        child = directory/'action.py'
        child.write_text("import io,json,os,sys,time\nfrom pathlib import Path\n"
            + f"sys.path.insert(0,{str(root/'ntpviz')!r})\nimport pipeline\n"
            + f"source=Path({str(source)!r}); sink=Path({str(sink)!r})\n"
            + "event=dict(kind=sys.argv[1],epoch=time.time(),success=False)\n"
              "try:\n"
              " if sys.argv[1]=='spool': source.write_bytes(b'fresh local qualification data')\n"
              " else:\n"
              "  os.environ['SSH_ORIGINAL_COMMAND']='stats-v1'\n"
              "  output=io.BytesIO(); pipeline.serve(source,output); sink.write_bytes(output.getvalue())\n"
              " event['success']=True\n"
              "except Exception as error: event['error']=str(error); raise\n"
              "finally:\n"
            + f" with Path({str(events)!r}).open('a') as stream: stream.write(json.dumps(event)+'\\n')\n")
        def observed():
            return [json.loads(line) for line in events.read_text().splitlines()] if events.exists() else []
        def wait_for(predicate):
            deadline = time.monotonic()+50
            while not predicate():
                if time.monotonic() > deadline:
                    raise TimeoutError(observed())
                time.sleep(.2)
        def ctl(*args, ok=True):
            result = run('systemctl', '--user', *args, ok=False)
            if ok and result.returncode:
                raise RuntimeError((args, result.returncode, result.stdout.decode(), result.stderr.decode()))
            return result
        try:
            for kind, name in names.items():
                service = directory/(name+'.service')
                service.write_text('[Service]\nType=oneshot\nTimeoutStartSec=10\n'
                    + f'ExecStart={sys.executable} -I -B {child} {kind}\n')
                timer = (root/f'ntpviz/permanent/ntpviz-{kind}.timer').read_text()
                timer = timer.replace('*:00:00 UTC', '*:*:00/20 UTC') if kind=='spool' else timer.replace('*:03:00 UTC', '*:*:03/20 UTC')
                timer = timer.replace('ntpviz-'+kind+'.service', name+'.service')
                (directory/(name+'.timer')).write_text(timer)
                ctl('--runtime', 'link', str(service), str(directory/(name+'.timer')))
            ctl('daemon-reload')
            print(json.dumps({'version':version, 'units':names,
                'timer_inputs':{kind:(directory/(name+'.timer')).read_text() for kind,name in names.items()}}),flush=True)
            ctl('start', names['spool']+'.service')  # Initial commissioning prime.
            ctl('start', names['spool']+'.timer', names['render']+'.timer')
            wait_for(lambda: any(e['kind']=='render' for e in observed()))
            first = observed(); assert all(e['success'] for e in first), first
            ctl('stop', names['render']+'.timer', names['spool']+'.timer')
            ctl('stop', names['render']+'.service', names['spool']+'.service')
            # Reproduce the retained stale-input condition without changing cutoff.
            os.utime(source, (time.time()-601, time.time()-601))
            mark = len(observed()); resumed=time.time()
            ctl('start', names['render']+'.timer')
            wait_for(lambda: len(observed())>mark)
            failed = observed()[mark:]; assert len(failed)==1 and failed[0].get('error')=='spool is stale', failed
            print(json.dumps({'old_resume_delay_seconds':failed[0]['epoch']-resumed,
                              'stale_rejected':failed}),flush=True)
            ctl('stop', names['render']+'.timer', names['render']+'.service')
            # Actual restore API, backward and forward, with exact retained bytes.
            for generation in ('1','2'):
                recurring.restore(config,generation)
                current=directory/'web/current'
                assert current.resolve().name==generation
                assert hashlib.sha256((current/'index.html').read_bytes()).hexdigest()==expected[generation]
            # Corrected commissioning sequence: one explicit prime, not a
            # scheduled acceptance sample or a retry of the failed collection.
            mark=len(observed()); ctl('start', names['spool']+'.service')
            assert observed()[mark:][0]['success'] and time.time()-source.stat().st_mtime<2
            resumed=time.time(); mark=len(observed())
            ctl('start', names['spool']+'.timer', names['render']+'.timer')
            def calendar_successes():
                # Count only render events on the test's declared calendar slots.
                return [e for e in observed()[mark:] if e['kind']=='render' and e['success']
                        and int(e['epoch'])%20 in (3,4,5)]
            wait_for(lambda: len(calendar_successes())>=2)
            assert all(e['success'] for e in observed()[mark:]), observed()
            print(json.dumps({'corrected_resume_epoch':resumed,'events':observed(),
                              'calendar_successes':calendar_successes(),
                              'exact_restore':True}),flush=True)
        finally:
            for name in names.values():
                ctl('stop',name+'.timer',name+'.service',ok=False)
                print(run('journalctl','--user','-u',name+'.timer','-u',name+'.service',
                          '--no-pager','-o','json',ok=False).stdout.decode(),flush=True)
                ctl('reset-failed',name+'.service',ok=False)
                for suffix in ('.timer','.service'):
                    link=runtime/'systemd/user'/(name+suffix)
                    if link.is_symlink():
                        assert link.resolve()==directory/(name+suffix)
                        link.unlink()
            ctl('daemon-reload')
            for name in names.values():
                for suffix in ('.timer','.service'):
                    assert ctl('show',name+suffix,'-p','LoadState','--value',ok=False).stdout.strip()==b'not-found'
    print('PASS native local timer lifecycle/freshness/restoration; no target or capacity claim',flush=True)


def spool_access(prepare=False):
    """Actual DAC and read-only mount regression; not a target/systemd trial."""
    if not Path('/run/.containerenv').exists():
        raise RuntimeError('disposable Podman container required')
    root = Path('/fixture'); stats = root/'stats'; spool = root/'spool'
    day = time.strftime('%Y%m%d', time.gmtime())
    if prepare:
        root.chmod(0o755)  # Match traversable /var/lib, not TemporaryDirectory 0700.
        stats.mkdir(); os.chown(stats, 999, 985); stats.chmod(0o750)
        spool.mkdir(); os.chown(spool, 0, 984); spool.chmod(0o2750)
        for stream, uid, gid in [('loopstats',999,985),('peerstats',999,985),('clockstats',999,985),('protostats',0,0)]:
            path = stats/(stream+'.'+day)
            path.write_text('complete record\n'); os.chown(path,uid,gid); path.chmod(0o640)
            os.link(path,stats/stream)
        return
    unit = configparser.ConfigParser(interpolation=None)
    unit.read('/recipe/units/ntpviz-spool.service'); service = unit['Service']
    assert (service['User'],service['Group'],service['SupplementaryGroups']) == ('root','ntpviz-read','ntp')
    assert service['CapabilityBoundingSet'] == '' and service['NoNewPrivileges'] == 'yes'
    assert service['ProtectSystem'] == 'strict' and service['ReadOnlyPaths'] == '/var/log/ntpstats'
    assert service['ReadWritePaths'] == '/var/lib/ntpviz-spool'
    # Numeric IDs reproduce the retained node access layout, not host accounts.
    def identity(uid, groups):
        return ['setpriv','--reuid='+str(uid),'--regid=984','--groups='+groups,
                '--bounding-set=-all','--inh-caps=-all','--ambient-caps=-all','--no-new-privs']
    command = ['python3','-I','-B','/recipe/pipeline.py','spool','--root',str(stats),'--destination',str(spool)]
    original = {p.name:(p.read_bytes(),p.stat().st_uid,p.stat().st_gid,p.stat().st_mode) for p in stats.iterdir()}
    old = run(*identity(999,'985'),'cat',str(stats/('protostats.'+day)),ok=False)
    assert old.returncode and b'Permission denied' in old.stderr
    run(*identity(0,'985'),*command)
    with tarfile.open(spool/'current.tar') as archive:
        names=archive.getnames(); assert 'protostats.'+day in names
        assert all(stream not in names for stream in ['loopstats','peerstats','clockstats','protostats'])
        assert archive.extractfile('protostats.'+day).read()==b'complete record\n'
    before=(spool/'current.tar').read_bytes()
    # A missing supplementary group must fail rather than silently omit streams.
    assert run(*identity(0,'984'),*command,ok=False).returncode
    assert (spool/'current.tar').read_bytes()==before
    assert not list(spool.glob('.snapshot-*'))
    probe = "from pathlib import Path; Path('/fixture/stats/protostats.DAY').open('ab')".replace('DAY',day)
    denied=run(*identity(0,'985'),'python3','-c',probe,ok=False)
    assert denied.returncode and b'Read-only file system' in denied.stderr
    assert run(*identity(997,'984'),'cat',str(stats/('protostats.'+day)),ok=False).returncode
    assert run(*identity(997,'984'),'touch',str(spool/'forbidden'),ok=False).returncode
    print(json.dumps({'reader_paths':{str(p):[p.stat().st_uid,p.stat().st_gid,oct(p.stat().st_mode & 0o7777)] for p in [root,spool,spool/'current.tar']}}),flush=True)
    assert run(*identity(997,'984'),'cat',str(spool/'current.tar')).stdout==before
    assert original=={p.name:(p.read_bytes(),p.stat().st_uid,p.stat().st_gid,p.stat().st_mode) for p in stats.iterdir()}
    print(json.dumps({'mixed_ownership_read':'pass','old_identity_reproduced':'pass',
                      'source_write_denied':'pass','reader_source_and_write_denied':'pass',
                      'reader_spool_read':'pass','last_good_preserved':'pass'}),flush=True)


def main():
    if not Path('/run/.containerenv').exists():
        raise RuntimeError('disposable Podman container required')
    for name in ['ntp', 'ntpviz-read']:
        run('useradd','--system','--user-group','--home-dir','/var/lib/'+name,'--shell','/bin/sh','--password','*',name)
    stats=Path('/var/log/ntpstats');stats.mkdir();run('chown','ntp:ntp',str(stats));stats.chmod(0o770)
    for stream in ['loopstats','peerstats']:
        p=stats/(stream+'.'+time.strftime('%Y%m%d',time.gmtime()))
        p.write_text('fixture record\n');p.chmod(0o640);run('chown','ntp:ntp',str(p))
    spool=Path('/var/lib/ntpviz-spool');spool.mkdir();run('chown','root:ntpviz-read',str(spool));spool.chmod(0o2750)
    dest=Path('/usr/local/lib/ntpviz');dest.mkdir(parents=True)
    shutil.copyfile('/recipe/pipeline.py',dest/'pipeline.py')
    run('python3','-I','-B',str(dest/'pipeline.py'),'spool','--root',str(stats),'--destination',str(spool))
    assert run('runuser','-u','ntpviz-read','--','cat',str(next(stats.iterdir())),ok=False).returncode
    assert run('runuser','-u','ntpviz-read','--','touch',str(spool/'forbidden'),ok=False).returncode
    home=Path('/var/lib/ntpviz-read');(home/'.ssh').mkdir(parents=True)
    home.chmod(0o755);(home/'.ssh').chmod(0o755)
    run('ssh-keygen','-q','-t','ed25519','-N','','-f','/tmp/client')
    pub=Path('/tmp/client.pub').read_text().strip()
    key=home/'.ssh/authorized_keys'
    key.write_text('restrict,from="127.0.0.1",command="/usr/bin/python3 -I -B /usr/local/lib/ntpviz/pipeline.py serve --file /var/lib/ntpviz-spool/current.tar" '+pub+'\n')
    key.chmod(0o644)
    Path('/run/sshd').mkdir(exist_ok=True)
    config=Path('/tmp/sshd.conf')
    config.write_text('Port 2222\nListenAddress 127.0.0.1\nHostKey /etc/ssh/ssh_host_ed25519_key\nUsePAM yes\nPasswordAuthentication no\nKbdInteractiveAuthentication no\nPermitRootLogin no\nPidFile /tmp/sshd.pid\n')
    run('/usr/sbin/sshd','-t','-f',str(config))
    sshd=sp.Popen(['/usr/sbin/sshd','-D','-e','-f',str(config)],stderr=open('/out/sshd.log','wb'))
    try:
        for _ in range(30):
            scan=run('ssh-keyscan','-p','2222','127.0.0.1',ok=False)
            if scan.stdout:break
            time.sleep(.1)
        Path('/tmp/known').write_bytes(scan.stdout)
        ssh=['ssh','-F','/dev/null','-p','2222','-i','/tmp/client','-o','IdentitiesOnly=yes','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile=/tmp/known','ntpviz-read@127.0.0.1']
        assert run(*ssh,'stats-v1').stdout==(spool/'current.tar').read_bytes()
        assert run(*ssh,'id',ok=False).returncode
        assert run(*ssh,'cat /etc/passwd',ok=False).returncode
        assert run(*ssh,'-o','ExitOnForwardFailure=yes','-R','127.0.0.1:2233:127.0.0.1:2222','stats-v1',ok=False).returncode
        key.write_text('expiry-time="20000101000000Z",'+key.read_text())
        assert run(*ssh,'stats-v1',ok=False).returncode
        key.unlink()
        assert run(*ssh,'stats-v1',ok=False).returncode
        print('PASS native SSH: allowed snapshot, forbidden commands/forwarding, key removal; source/write denied',flush=True)
    finally:
        sshd.terminate();sshd.wait(timeout=10)
    cert=Path('/etc/ssl/local.theama.co');cert.mkdir()
    run('openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=ntpviz.local.theama.co','-addext','subjectAltName=DNS:ntpviz.local.theama.co','-keyout',str(cert/'STAR_local_theama_co.key'),'-out',str(cert/'STAR_local_theama_co.crt'))
    shutil.copyfile(cert/'STAR_local_theama_co.crt',cert/'STAR_local_theama_co.ca-bundle')
    with open('/etc/hosts','a') as f:f.write('\n127.0.0.1 ntpviz.local.theama.co\n')
    run('a2enmod','ssl')
    site=Path('/etc/apache2/sites-available/002-ntpviz.local.theama.co-ssl.conf')
    original=Path('/vhost').read_text();site.write_text(original)
    run('a2ensite',site.name)
    web=Path('/var/www/ntpviz');(web/'releases/1').mkdir(parents=True)
    (web/'releases/1/index.html').write_text('generation-one')
    (web/'releases/1/private.key').write_text('fixture forbidden')
    (web/'current').symlink_to(web/'releases/1')
    run('apache2ctl','configtest');run('apache2ctl','start')
    ctx=ssl.create_default_context(cafile=str(cert/'STAR_local_theama_co.crt'))
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),urllib.request.HTTPSHandler(context=ctx))
    def get(path=''):
        try:
            with opener.open('https://ntpviz.local.theama.co/'+path,timeout=5) as r:return r.status,r.read()
        except urllib.error.HTTPError as error:return error.code,b''
    try:
        assert get()[0]==403
        site.write_text(original.replace('Require ip 10.1.0.0/16','Require ip 127.0.0.1 10.1.0.0/16'))
        run('apache2ctl','configtest');run('apache2ctl','graceful')
        for _ in range(30):
            if get()[0]==200:break
            time.sleep(.1)
        assert get()==(200,b'generation-one')
        assert get('private.key')[0]==403
        (web/'releases/2').mkdir();(web/'releases/2/index.html').write_text('generation-two')
        (web/'next').symlink_to(web/'releases/2');os.replace(web/'next',web/'current')
        assert get()==(200,b'generation-two')
        (web/'next').symlink_to(web/'releases/1');os.replace(web/'next',web/'current')
        assert get()==(200,b'generation-one')
        site.write_text(original);run('apache2ctl','configtest');run('apache2ctl','graceful')
        for _ in range(30):
            if get()[0]==403:break
            time.sleep(.1)
        assert get()[0]==403
        print('PASS native Apache: TLS, denied/allowed access, static publication/restoration and graceful reload',flush=True)
    finally:run('apache2ctl','stop',ok=False)

if __name__=='__main__':
    if sys.argv[1:]==['--build-launch']: build_launch()
    elif sys.argv[1:]==['--timer-lifecycle']: timer_lifecycle()
    elif sys.argv[1:]==['--prepare-spool-access']: spool_access(prepare=True)
    elif sys.argv[1:]==['--spool-access']: spool_access()
    elif not sys.argv[1:]: main()
    else: raise SystemExit('unknown qualification mode')
