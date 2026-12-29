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
    assert digest.hexdigest() == "83baa3e176e6831bd1e642385de4f87606d202f44b5812df585e6f344d8f2f48"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    t = pages[10]
    assert "GPQA-D Avg. Recovery" in t
    rows = [list(map(D, row.split())) for row in re.findall(r"(?:\d+\.\d\d ){6}\d+\.\d\d",t)]
    assert len(rows) == 33
    bad = []
    for j,row in enumerate(rows):
        mean = sum(row[:5])/5
        if abs(mean-row[5]) > D("0.01"):
            print(j, row, mean)
            bad.append(j)
    assert bad == [4,19,30]
    # Any common weighted mean must commute with this linear combination.
    coeff = list(map(D, "0.428 0.175 0.142 0.457 -0.202 -1".split()))
    ids = [25,27,29,31,32,30]
    diff = [sum(c*rows[j][k] for c,j in zip(coeff,ids)) for k in range(6)]
    bound = sum(map(abs,coeff))*D("0.005")
    assert max(diff[:5])+bound < 0 < diff[5]-bound
    print("Five task differences and Avg. difference", diff, "rounding bound", bound)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E006.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
