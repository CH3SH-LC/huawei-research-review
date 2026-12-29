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
    assert digest.hexdigest() == "40da5168e56558556dee680113ba126154e603c49151a1399ea2f33c3a9f0755"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert 'state-of-the-art performance on particularly challenging datasets such as Math- Vision' in pages[2]
    s=pages[9]
    assert 'Revisual-R1 [6] 73.1 48.8' in s
    assert 'AnE-3rd 81.2 43.9 62.3 51.3 93.5 58.1 34.6 69.9 61.9' in s
    assert 'second-best results are underlined' in s
    print('MathVision gap',D('48.8')-D('43.9'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E071.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
