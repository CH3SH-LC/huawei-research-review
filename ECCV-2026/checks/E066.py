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
    assert digest.hexdigest() == "b77512b49913f5f95433068b547d014c469aaba784dd7941c388788ee601c0a9"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    assert 'SAM2 [30], Depth Pro [?], and PiDiNet [35]' in pages[5]
    print('Page 6: Depth Pro [?]')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E066.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
