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
    assert digest.hexdigest() == "987264153d2b2044421c06c772d1fa363fbef17226eea0fa1a42b6b447938e35"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert 'SA-Points are used only for view selection' in pages[9]
    assert '‡+SA-ResGS) further reduces AUSE to 0.297' in pages[11]
    assert '†+SA-ResGS (0.297)' in pages[12]
    assert '‡ denotes fixed-order view selection' in pages[12]
    assert '† indicates dynamically updated view selection' in pages[12]
    assert '‡+ResGS' in pages[11] and '‡+ResGS' in pages[12]
    assert all(v in p for v in ('0.327','0.323','0.297') for p in pages[11:13])
    print('AUSE reduction between the last two entries',D('0.323')-D('0.297'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E057.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
