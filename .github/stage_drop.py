"""Stage only approved player files in a disposable portfolio checkout."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from assemble import ROOT, assemble
from project_files import FILES, validate

GAME = "drop-universe"


def stage(source, root=ROOT):
    target = root / GAME
    validate(GAME, source)
    validate(GAME, target)
    # The two sets must match exactly. Never mirror or delete a directory tree.
    changed = []
    for name in sorted(FILES[GAME]):
        data = (source / name).read_bytes()
        if data != (target / name).read_bytes():
            (target / name).write_bytes(data)
            changed.append(name)
    return changed


if __name__ == "__main__":
    source = Path(sys.argv[1])
    changed = stage(source)
    print(f"滴球共 {len(FILES[GAME])} 个玩家文件，更新 {len(changed)} 个。")
    if changed:
        subprocess.run([sys.executable, "-B", ROOT / ".github/test_assemble.py"], check=True)
        with TemporaryDirectory() as folder:
            out = Path(folder) / "site"
            assemble(out)
            for name in FILES[GAME]:
                if (out / GAME / name).read_bytes() != (source / name).read_bytes():
                    raise ValueError(f"Player build changed during assembly: {name}")
