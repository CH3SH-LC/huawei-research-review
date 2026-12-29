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
    assert digest.hexdigest() == "30fd9b525af7eb2ecfb6ef00ff19d23b093087f56bf306648617937565e238d3"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    t = pages[10]
    assert "average absolute difference" in t and "TEI EquiSteer" in t
    rows = [list(map(D,row.split())) for row in re.findall(r"(?:0\.\d{3} ){6}0\.\d{3}",t)]
    assert len(rows)==9
    values = [r[-2] for r in rows[:8]]
    result = sum(abs(v-D("0.5")) for v in values)/8
    reported = rows[8][-2]
    print(values, result, reported)
    assert abs(result-reported)>D("0.001")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E008.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
