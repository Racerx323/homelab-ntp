#!/usr/bin/python3
"""Commissioning measurement regressions; native lifecycle has its own opt-in mode."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'ntpviz'))
import acceptance as app


class Acceptance(unittest.TestCase):
    def test_html_fragment_and_error_page(self):
        app.http(b'<!doctype html><h1>node</h1>', 200, 'html')
        with self.assertRaises(ValueError):
            app.http(b'<!doctype html>denied', 403, 'html')
        with self.assertRaises(ValueError):
            app.http(b'not a PNG', 200, 'png')

    def test_auth_denial_is_not_transport_failure(self):
        row = dict(returncode=255, stdout='', stderr='reader@node: Permission denied (publickey,password).\r\n')
        app.authentication_denied(row, 'reader@node')
        with self.assertRaises(ValueError):
            app.authentication_denied(dict(row, stderr='Connection closed by node'), 'reader@node')

    def test_absent_units_differ_from_failed_measurement(self):
        app.units_absent(dict(returncode=1, stdout='', stderr=''))
        with self.assertRaises(ValueError):
            app.units_absent(dict(returncode=1, stdout='', stderr='Failed to connect to bus'))

    def test_munin_host_is_explicit(self):
        app.munin_selection('list MASTER', 'cpu ntpviz_health\n', 'MASTER', ['cpu', 'ntpviz_health'])
        with self.assertRaises(ValueError):
            app.munin_selection('list', '\n', 'MASTER', ['cpu', 'ntpviz_health'])

    def test_supervision_uses_timeservice_and_rejects_wrong_owner(self):
        import copy
        config = dict(gpsd=['/usr/local/sbin/gpsd'], ntpd=['/usr/local/sbin/ntpd'])
        observed = dict(services={name: 'active' for name in
                        ('timeservice.service', 'munin-node.service', 'cron.service')},
                        processes=[dict(comm=name, exe=config[name][0],
                        cgroup='0::/system.slice/timeservice.service\n') for name in config])
        observed['services']['gpsd.service'] = 'inactive'
        app.supervision(observed, config)
        changed = copy.deepcopy(observed)
        changed['processes'][0]['cgroup'] = '0::/system.slice/gpsd.service'
        with self.assertRaises(ValueError): app.supervision(changed, config)
        changed = copy.deepcopy(observed)
        changed['processes'].pop()
        with self.assertRaises(ValueError): app.supervision(changed, config)

    def test_native_oneshot_completion_and_identity(self):
        row = dict(UNIT='job.service', INVOCATION_ID='a'*32, _BOOT_ID='b'*32, JOB_RESULT='done')
        app.native_success([row], 'b'*32, 'job.service', 'a'*32)
        for rows, boot in [([row,row], 'b'*32), ([row], 'c'*32),
                           ([dict(row, JOB_RESULT='failed')], 'b'*32)]:
            with self.assertRaises(ValueError):
                app.native_success(rows, boot, 'job.service', 'a'*32)

    def test_fresh_prime_and_stale_observation(self):
        row = dict(boot_id='current', uid=0, gid=100, mode=0o640, regular=True,
                   nlink=1, bytes=4096, observed_epoch=1000, mtime_epoch=990)
        app.fresh_spool(row, 'current', 100, 1010)
        for changed in [dict(row,mtime_epoch=400), dict(row,observed_epoch=900),
                        dict(row,boot_id='other'), dict(row,regular=False), dict(row,gid=200)]:
            with self.assertRaises(ValueError):
                app.fresh_spool(changed, 'current', 100, 1010)


class Scheduled(unittest.TestCase):
    def test_complete_window_and_missing_duplicate_failed_cycles(self):
        import copy
        cycles = []
        for i in range(24):
            invocation = format(i, '032x')
            slot = 180 + i * 3600
            cycles.append(dict(invocation=invocation, calendar_epoch=slot,
                journal=[dict(UNIT='ntpviz-render.service', INVOCATION_ID=invocation,
                              _BOOT_ID='b'*32, __REALTIME_TIMESTAMP=str(slot*1000000)),
                         dict(UNIT='ntpviz-render.service', INVOCATION_ID=invocation,
                              _BOOT_ID='b'*32, JOB_RESULT='done',
                              __REALTIME_TIMESTAMP=str((slot+22)*1000000))],
                summary=dict(success=True, cleanup_ok=True, boot_id='b'*32,
                             source_boot_id='c'*32, started_epoch=slot+1,
                             finished_epoch=slot+21, elapsed_seconds=20,
                             memory_peak_bytes=240*1024**2,
                             resource_admission=dict(accepted=True), accounting=dict(complete=True),
                             input=dict(hostname='j2-svntp1', captured_epoch=slot-180))))
        def check(rows):
            app.scheduled_cycles(rows, 0, 86400, 'b'*32, 'c'*32)
        check(cycles)
        for rows in (cycles[:-1], cycles[:-1]+[cycles[0]]):
            with self.assertRaises(ValueError): check(rows)
        rows = copy.deepcopy(cycles)
        rows[5]['summary']['success'] = False
        with self.assertRaises(ValueError): check(rows)


    def test_timer_definition_accepts_omitted_empty_property_only_with_native_array(self):
        properties = ('FragmentPath=/etc/systemd/system/ntpviz-render.timer\n'
                      'DropInPaths=\nPersistent=no\n'
                      'TimersCalendar={ OnCalendar=*-*-* *:03:00 UTC ; next_elapse=(null) }\n')
        app.timer_definition(properties, 'a(stt) 0\n', 'ntpviz-render', '*-*-* *:03:00')
        for monotonic in ('', 'a(stt) 1 "OnBootUSec" 1000 2000'):
            with self.assertRaises(ValueError):
                app.timer_definition(properties, monotonic, 'ntpviz-render', '*-*-* *:03:00')
        with self.assertRaises(ValueError):
            app.timer_definition(properties.replace('Persistent=no', 'Persistent=yes'),
                                 'a(stt) 0', 'ntpviz-render', '*-*-* *:03:00')

    def test_closeout_correlates_all_runs_and_rejects_extras(self):
        import copy
        master, node, summaries = [], [], []
        starting = '7d4958e842da4a758f6c1cdc7b36dcc5'
        for i in range(24):
            for rows, unit, offset, boot in [(node, 'ntpviz-spool.service', 0, 'c'*32),
                                            (master, 'ntpviz-render.service', 180, 'b'*32)]:
                begin = i * 3600 + offset
                base = dict(UNIT=unit, INVOCATION_ID=format(i, '032x'), _BOOT_ID=boot)
                rows.extend([dict(base, MESSAGE_ID=starting, __REALTIME_TIMESTAMP=str(begin*1000000)),
                             dict(base, JOB_RESULT='done', __REALTIME_TIMESTAMP=str((begin+22)*1000000))])
            summaries.append(dict(success=True, cleanup_ok=True, boot_id='b'*32, source_boot_id='c'*32,
                                  started_epoch=i*3600+181, finished_epoch=i*3600+201,
                                  elapsed_seconds=20, memory_peak_bytes=1024,
                                  resource_admission=dict(accepted=True), accounting=dict(complete=True),
                                  input=dict(hostname='j2-svntp1', captured_epoch=i*3600+1)))
        def check(m=master, n=node, s=summaries):
            return app.closeout(m,n,s,0,86400,'b'*32,'c'*32)
        self.assertEqual(check()['cycles'],24)
        for m,n,s in [(master+[master[0]],node,summaries),(master,node[:-1],summaries),
                      (master,node,summaries+[summaries[0]])]:
            with self.assertRaises(ValueError):check(m,n,s)
        for key, value in [('success',False),('accounting',{'complete':False}),
                           ('input',{'captured_epoch':3600*5-100})]:
            bad=copy.deepcopy(summaries);bad[5][key]=value
            with self.assertRaises(ValueError):check(s=bad)

if __name__ == '__main__':
    unittest.main()
