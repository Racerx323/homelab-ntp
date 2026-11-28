"""Read effective cgroup-v2 controls before any build or collection work."""
import json
from pathlib import Path

MEMORY_MAX = 1024**3


def admit(tasks, record, root=Path('/sys/fs/cgroup'), membership=Path('/proc/self/cgroup')):
    """Always retain observations before rejection. Alternate paths are for local tests."""
    report = {'phase': 'resource-admission', 'accepted': False,
              'expected': {'memory.max': MEMORY_MAX, 'cpu_ratio': 0.5,
                           'pids.max': tasks}, 'observed': {}, 'errors': []}
    observed, errors = report['observed'], report['errors']
    try:
        rows = membership.read_text().splitlines()
        matches = [x[3:] for x in rows if x.startswith('0::')]
        if len(matches) != 1 or not matches[0].startswith('/') or '..' in Path(matches[0]).parts:
            raise ValueError('invalid unified cgroup membership')
        root = root.resolve(strict=True)
        group = (root / matches[0].lstrip('/')).resolve(strict=True)
        group.relative_to(root)
        if group == root:
            raise ValueError('workload must have a non-root cgroup')
        observed['group'] = str(group)

        def read(path):
            try:
                value = path.read_text().strip()
                observed[str(path.relative_to(root))] = value
                return value
            except OSError as error:
                observed[str(path.relative_to(root))] = {'error': str(error)}
                raise

        def number(path):
            value = int(read(path))
            if value < 0:
                raise ValueError('negative counter: ' + str(path))
            return value

        controllers = read(root / 'cgroup.controllers').split()
        if not {'memory', 'cpu', 'pids'} <= set(controllers):
            raise ValueError('required root controllers unavailable')
        for current in (group, *group.parents):
            if current == root:
                break
            mem = read(current / 'memory.max')
            quota, period = read(current / 'cpu.max').split()
            pids = read(current / 'pids.max')
            if current == group:
                if mem != str(MEMORY_MAX) or pids != str(tasks):
                    errors.append('workload memory/task limit mismatch')
                if quota == 'max' or int(period) <= 0 or int(quota)*2 != int(period):
                    errors.append('workload CPU quota mismatch')
            else:
                if mem != 'max' and int(mem) < MEMORY_MAX:
                    errors.append('ancestor memory limit below workload contract')
                if pids != 'max' and int(pids) < tasks:
                    errors.append('ancestor task limit below workload contract')
                if quota != 'max' and (int(period) <= 0 or int(quota)*2 < int(period)):
                    errors.append('ancestor CPU quota below workload contract')
            enabled = read(current.parent / 'cgroup.subtree_control').split()
            if not {'memory', 'cpu', 'pids'} <= set(enabled):
                errors.append('ancestor controller delegation missing')
        number(group / 'memory.current')
        number(group / 'memory.peak')
        events = dict(line.split() for line in read(group / 'memory.events').splitlines())
        for key in ('max', 'oom', 'oom_kill'):
            if int(events[key]) < 0:
                raise ValueError('invalid memory event counter')
        cpu = dict(line.split() for line in read(group / 'cpu.stat').splitlines())
        if int(cpu['usage_usec']) < 0:
            raise ValueError('invalid CPU usage counter')
    except (OSError, ValueError, KeyError) as error:
        errors.append(str(error))
    report['accepted'] = not errors
    record(report)
    print(json.dumps(report, sort_keys=True), flush=True)
    if errors:
        raise ValueError('effective resource admission failed: ' + '; '.join(errors))
    return report
