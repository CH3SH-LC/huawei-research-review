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
    assert digest.hexdigest() == "9a3db2aa61c410d08f996d98397f701fd7860e0adec38427239039918742d404"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==20 and 'HUAWEI' in pages[0]
    assert 'CreatiLayout [64]' in pages[3]
    for p in (9,10,11,12):
        assert 'creatilayout [65]' in pages[p-1].lower()
    a,b=pages[18].split('64. Zhang, H.,')[1].split('65. Zhang, H.,')
    assert 'Creatilayout:' in a and 'Creatidesign:' in b
    print('CreatiLayout [64], CreatiDesign [65]')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E074.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
