"""Single W-008 informational test via the installed W-022 adapter."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import socket
import sys

path = Path('/usr/libexec/operation-supervision/delivery.py')
if socket.gethostname() != 'j2-svpi3bmf' or hashlib.sha256(path.read_bytes()).hexdigest() != sys.argv[1]:
    raise SystemExit('dispatcher drift')
api = runpy.run_path(str(path))
alert = dict(operation='W-008-TEST', incident='CLIENT-LOSS-TEST', reason='observer-loss',
             role='primary', severity='info', phase='rehearsal', event='test',
             detected='test', progress='zero-verified', deadline='none', action='confirm-receipt-only')
request = api['prepare'](alert, 'Aaron', 'apprise-api')
target = dict(host=api['HOST'], port=443, key='apprise', actor='Aaron', role='primary', route='apprise-api')
folder = Path(os.environ['STATE_DIRECTORY'])
if not folder.name.startswith('w008-test-') or any(folder.iterdir()):
    raise SystemExit('attempt exists')
status = api['send_once'](folder, request, target, approved=api['encode']([request,target]))
print(json.dumps(dict(status=status)), flush=True)
if status != 'accepted':
    raise SystemExit(1)
