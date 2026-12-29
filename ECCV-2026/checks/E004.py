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
    assert digest.hexdigest() == "3b097655de75eaceb139bd97609ee80f815824fc24fe41fb30f14f868e13f1f8"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert "Table 3 reports the control to diversity behavior across scales" in pages[14]
    t = pages[8].split("Table 3:")[1]
    for x in ["different seeds", "47.98 0.5115", "37.65 0.4787", "20.23 0.1944"]:
        assert x in t
    assert "guidance" not in t.lower()
    print(t)
    print("Compare the three method rows with the guidance-scale reference on page 15.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E004.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
