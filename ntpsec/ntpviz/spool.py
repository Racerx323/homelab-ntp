#!/usr/bin/python3
"""Permanent spool entrypoint: enforce node reserve before the shared collector."""
import argparse
import os
from pathlib import Path
import sys
import stat

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline


def run(source, destination):
    destination = pipeline.directory(destination)
    def admission(directory):
        space = os.statvfs(directory)
        if (space.f_bavail * space.f_frsize < 10 * 1024**3 + 140 * 1024**2 or
                not space.f_files or space.f_favail / space.f_files < .05):
            raise ValueError('node spool reserve floor failed')
        # The shared lock excludes a running writer. Remove only its verified
        # abandoned temp files; retain current.tar regardless of admission outcome.
        for path in directory.iterdir():
            info = path.lstat()
            if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or
                    info.st_uid != os.geteuid() or info.st_size > pipeline.ARCHIVE_LIMIT):
                raise ValueError('unsafe spool object')
            if path.name.startswith('.snapshot-'):
                path.unlink()
            elif path.name not in ('current.tar', '.spool.lock'):
                raise ValueError('unknown spool object')
    pipeline.spool(source, destination, admission=admission)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o027)
    run(args.root, args.destination)
