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
    assert digest.hexdigest() == "9db7e9cd12c522912cc2d5a249c33f6c3ae2790f762713123b0a8eeef0bbc334"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 16 and "arXiv:2601.17399v1" in pages[0]
    assert 'Huawei' in pages[0] and '207,843' in pages[0] and '207,843' in pages[5]
    row=[32156,30248,28763,25687,33584,25533]
    col=[59400,59750,41933,14888]
    assert all(f'{n:,}' in pages[6] for n in row)
    assert 'Total Samples 59,400 59,750 41,933 14,888 207,843' in pages[6]
    assert sum(row)==sum(col)==175971
    print('Row sum',sum(row),'column sum',sum(col),'gap',207843-sum(row))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260117399.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
