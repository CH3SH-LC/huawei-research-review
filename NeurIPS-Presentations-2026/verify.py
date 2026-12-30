"""Check five presentations offline. / 离线核对五份会议材料。"""
from pathlib import Path
import csv
import hashlib
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O / 请勿关闭断言")
root = Path(__file__).resolve().parent
for line in (root / "SHA256SUMS.txt").read_text("utf-8").splitlines():
    digest, name = line.split("  ", 1)
    path = (root / name).resolve()
    assert root in path.parents and hashlib.sha256(path.read_bytes()).hexdigest() == digest, name
with (root / "presentations.csv").open(encoding="utf-8-sig", newline="") as f:
    entries = list(csv.reader(f))[1:]
assert len(entries) == len({r[0] for r in entries}) == 5
for r in entries:
    folder = root / r[0]
    assert folder.parent == root and folder.is_dir()
    assert hashlib.sha256((root / r[8]).read_bytes()).hexdigest() == r[9]
    assert r[-1] == r[0] + "/check.py"
    print(r[0], flush=True)
    subprocess.run([sys.executable, "-B", str(folder / "check.py")], cwd=folder, check=True)
print("5 presentations checked / 5 份材料核验通过")
