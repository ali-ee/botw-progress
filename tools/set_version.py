"""Write the release version into paths.py before a build (the release workflow runs it).

    python tools/set_version.py 0.5.0
"""
import re
import sys
from pathlib import Path

PATHS = Path(__file__).resolve().parent.parent / 'paths.py'
SEMVER = re.compile(r'\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?')


def set_version(version, path=PATHS):
    if not SEMVER.fullmatch(version):
        raise SystemExit(f'Not a version: {version!r}')
    text = path.read_text(encoding='utf-8')
    new, n = re.subn(r"^VERSION = '[^']*'$", f"VERSION = '{version}'", text, count=1, flags=re.M)
    if n != 1:
        raise SystemExit(f'No VERSION line in {path}')
    path.write_text(new, encoding='utf-8')


if __name__ == '__main__':
    set_version(sys.argv[1])
    print(f'paths.py: VERSION = {sys.argv[1]!r}')
