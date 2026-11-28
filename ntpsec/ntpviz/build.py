#!/usr/bin/python3
"""Build only a deployable ntpviz/Python release from the pinned publisher source."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resource_admission

SOURCE_SHA256='6fb191cddaf607e7754b1f6915a1a61dc4018b3e4eef3d2ffacec961c9682949'

def build(source, output):
    if os.geteuid()==0: raise ValueError('source build must be unprivileged')
    # The journal captures the flushed admission report, including rejection.
    resource_admission.admit(128, lambda report: None)
    source=Path(source).resolve(strict=True);output=Path(output).absolute()
    if output.exists() or output.parent.resolve()!=output.parent:raise ValueError('new direct output required')
    if hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE_SHA256:raise ValueError('source digest mismatch')
    output.mkdir(mode=0o700)
    try:
        with tempfile.TemporaryDirectory(prefix='.ntpviz-build-',dir=output.parent) as tmp:
            work=Path(tmp)
            with tarfile.open(source) as archive:
                for item in archive:
                    parts=Path(item.name).parts
                    if not parts or parts[0]!='ntpsec-1.2.5' or '..' in parts or item.name.startswith('/'):
                        raise ValueError('unsafe source member')
                    dest=work/item.name
                    if item.isdir():dest.mkdir(parents=True,exist_ok=True)
                    elif item.isfile():
                        dest.parent.mkdir(parents=True,exist_ok=True)
                        with dest.open('wb') as f:shutil.copyfileobj(archive.extractfile(item),f)
                        dest.chmod(item.mode & 0o755)
                    elif item.issym() and item.name=='ntpsec-1.2.5/include/PIVOT.h' and item.linkname=='../PIVOT.h':
                        dest.parent.mkdir(parents=True,exist_ok=True);dest.symlink_to(item.linkname)
                    else:raise ValueError('unsupported source member')
            tree=work/'ntpsec-1.2.5';stage=work/'stage'
            env=dict(os.environ,LC_ALL='C.UTF-8',PYTHONDONTWRITEBYTECODE='1',PYTHON='/usr/bin/python3')
            steps=[['configure','--prefix=/opt/ntpviz','--pythondir=/opt/ntpviz/python','--pythonarchdir=/opt/ntpviz/python','--disable-doc','--enable-pylib=ext'],['build','-j2'],['install','--destdir='+str(stage)]]
            for index,args in enumerate(steps):
                with (output/(str(index)+'.log')).open('wb') as log:
                    subprocess.run(['/usr/bin/python3','./waf']+args,cwd=tree,env=env,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=1200)
            installed=stage/'opt/ntpviz'
            shutil.copytree(installed/'python/ntp',output/'python/ntp',ignore=shutil.ignore_patterns('__pycache__','*.pyc','*.pyo'))
            (output/'bin').mkdir();shutil.copyfile(installed/'bin/ntpviz',output/'bin/ntpviz')
            (output/'launcher.py').write_text("import pathlib,runpy,sys\np=pathlib.Path(__file__).resolve().parent\nsys.path.insert(0,str(p/'python'))\nrunpy.run_path(str(p/'bin/ntpviz'),run_name='__main__')\n")
            check=subprocess.run([sys.executable,'-I','-B',str(output/'launcher.py'),'--version'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=15)
            (output/'version.txt').write_bytes(check.stdout+check.stderr)
            files={str(p.relative_to(output)):hashlib.sha256(p.read_bytes()).hexdigest() for p in output.rglob('*') if p.is_file() and p.suffix!='.log'}
            (output/'manifest.json').write_text(json.dumps(dict(source_sha256=SOURCE_SHA256,python=sys.version,architecture=os.uname().machine,files=files),indent=2)+'\n')
    except BaseException:
        (output/'FAILED').write_text('Build failed; inspect retained logs. Not a deployable release.\n')
        raise

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();build(a.source,a.output)
