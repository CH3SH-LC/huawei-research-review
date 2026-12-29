"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "0c8c4d1ae2b1f84ff0309efd4afe86c5579c37d2979627f6b275c8560ac43e85"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert "one of four mutually exclusive outcomes" in pages[9]
    t = pages[10]
    rows = [list(map(D,row.split())) for row in re.findall(r"(?:\d+\.\d ){8}\d+\.\d(?!\d)",t)]
    assert len(rows)==13 and "Doubao-Seed-1.8 [7] - 30.6 47.5" in t
    totals = [sum(r[4:8]) for r in rows]
    print("CS + NR + FA + PC, Table 2 order", totals)
    assert totals[0] == D("93.9") and totals[0]+4*D("0.05")<100
    assert all(abs(x-100)<=D("0.1") for x in totals[1:])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E011.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
