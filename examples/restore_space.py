"""Read-only Phase 0 example: python3 examples/restore_space.py /path/to/mount

The archive is already on disk. On one filesystem we need 4 GiB for the
expanded destination, another 4 GiB while staging still exists, 512 MiB
for temporary copies and 512 MiB of headroom. With 8 GiB free, stop:
we need 9 GiB. Replace these estimates with your own peak sizes, rounding
up to whole MiB. For separate mounts, budget and check each independently.
Recheck immediately before extraction; this check reserves no space.

Offline tests: python3 -m doctest examples/restore_space.py

>>> required_bytes(1024, 0, 0, 0)
1073741824
>>> needed = required_bytes(4096, 4096, 512, 512)
>>> needed
9663676416
>>> check_space(8 * 1024**3, needed)
Traceback (most recent call last):
    ...
SystemExit: Stop: missing bytes: 1073741824
>>> check_space(needed - 1, needed)
Traceback (most recent call last):
    ...
SystemExit: Stop: missing bytes: 1
>>> check_space(needed, needed)
"""

import argparse
import shutil


def required_bytes(destination_mib, staging_mib, temporary_mib, reserve_mib):
    return (destination_mib + staging_mib + temporary_mib + reserve_mib) * 1024**2


def check_space(free, needed):
    if free < needed:
        raise SystemExit(f"Stop: missing bytes: {needed - free}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check an existing restore filesystem")
    parser.add_argument("path")
    free = shutil.disk_usage(parser.parse_args().path).free
    needed = required_bytes(4096, 4096, 512, 512)
    check_space(free, needed)
    print(f"Space check passed: {free} bytes free, {needed} required")
