#!/usr/bin/python3
"""Finite trial job. Root-owned admission inputs; at most two starts, no retries."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline
import resource_admission


def resources():
    rows = Path('/proc/self/cgroup').read_text().splitlines()
    relative = next(x[3:] for x in rows if x.startswith('0::'))
    root = Path('/sys/fs/cgroup')
    group = (root/relative.lstrip('/')).resolve(strict=True)
    group.relative_to(root)
    peak = int((group/'memory.peak').read_text())
    cpu = dict(line.split() for line in (group/'cpu.stat').read_text().splitlines())
    return dict(memory_peak_bytes=peak, cpu_usage_usec=int(cpu['usage_usec']))


def run(config, state, web, command):
    state, web = pipeline.directory(state), pipeline.directory(web)
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    if time.time() > config['expires_epoch'] or config['master_boot_id'] != boot:
        raise ValueError('trial expired or master boot changed')
    with (state/'job.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        # Claim before any network access. Failed/uncertain attempts are consumed.
        for attempt in (1, 2):
            record = state/f'attempt-{attempt}'
            try:
                record.mkdir(mode=0o700)
                break
            except FileExistsError:
                continue
        else:
            raise ValueError('both trial attempts consumed')
        started = time.time()
        result = dict(started_epoch=started, attempt=attempt, success=False)
        try:
            resource_admission.admit(64, lambda report: result.update(resource_admission=report))
            archive = record/'input.tar'
            ssh = ['/usr/bin/ssh','-F','/dev/null','-b','10.1.3.83',
                   '-o','BatchMode=yes','-o','IdentitiesOnly=yes',
                   '-o','StrictHostKeyChecking=yes',
                   '-o','UserKnownHostsFile=/etc/ntpviz-known-hosts',
                   '-o','HostKeyAlias=10.1.0.137',
                   '-o','ConnectTimeout=10','-o','ConnectionAttempts=1',
                   '-o','ServerAliveInterval=10','-o','ServerAliveCountMax=2',
                   '-i','/var/lib/ntpviz/id_ed25519',
                   'ntpviz-read@10.1.0.51','stats-v1']
            with archive.open('xb') as output, (record/'ssh.stderr').open('xb') as err:
                subprocess.run(ssh,stdout=output,stderr=err,check=True,timeout=120)
            snapshot = pipeline.receive(archive,state/'snapshots')
            manifest = json.loads((snapshot/'manifest.json').read_text())
            if manifest['hostname'] != 'j2-svntp1' or manifest['boot_id'] != config['node_boot_id']:
                raise ValueError('source identity or boot continuity changed')
            if not started-600 <= manifest['captured_epoch'] <= time.time()+30:
                raise ValueError('snapshot outside trial freshness bound')
            generation = pipeline.render(snapshot,web/'releases',command,'j2-svntp1')
            result.update(generation=str(generation), snapshot=str(snapshot))
            elapsed = time.time()-started
            # These are conservative admission-to-publication trial limits, not capacity claims.
            size = sum(p.stat().st_size for p in generation.rglob('*') if p.is_file())
            result.update(resources())
            if elapsed > 300 or size > 128*1024**2 or result["memory_peak_bytes"] > 512*1024**2:
                raise ValueError('trial publication duration/output gate failed')
            previous = pipeline.publish(web/'releases',generation,web/'current')
            result.update(success=True,elapsed_seconds=elapsed,output_bytes=size,previous=previous)
        except BaseException as error:
            result['error'] = str(error)[-4096:]
            raise
        finally:
            result['finished_epoch'] = time.time()
            (record/'result.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    os.umask(0o077)
    config = json.loads(pipeline.regular('/etc/ntpviz-trial.json',65536))
    run(config,Path('/var/lib/ntpviz'),Path('/var/www/ntpviz'),
        ['/usr/bin/python3','-I','-B','/opt/ntpviz/release/launcher.py'])
