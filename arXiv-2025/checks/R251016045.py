"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对署名作者稿和指定表格。脚本只读 PDF，不调用任何模型。
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import hashlib
import re
import sys
import fitz


def check(pdf):
    with Path(pdf).open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(262144), b""):
            digest.update(block)
    assert digest.hexdigest() == "97d2f1bdfa93d21b10bb67c5755b6ceae8a6dd06e1f3d56ea7112408ddc0eaa3"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2510.16045v1" in pages[0]
    t = pages[8]
    rows = [list(map(D,m.split())) for m in re.findall(r"FP4\.25 ((?:\d\.\d\d ){5}\d\.\d\d)",t)]
    assert len(rows)==3 and "3.08x/1.74x/1.11x over cuBLAS(W16A16)" in pages[9]
    print("Peak per model", [max(r) for r in rows])
    assert max(rows[-1])==D("3.30") and sum(x>D("3.08") for x in rows[-1])==5
    for a in (D("0.875"),D("0.125")):
        assert f"2−1 × {a} = ±{a}" in pages[2]
        print("2^(-1) times",a,"equals",a/2,"printed",a)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R251016045.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
