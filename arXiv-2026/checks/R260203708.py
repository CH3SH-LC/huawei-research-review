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
    assert digest.hexdigest() == "226424e49cb10059c64842d1b7d7520fd694a0d63051b0b4ce413d9f9f77f7de"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 16 and "arXiv:2602.03708v3" in pages[0]
    assert 'Centre for Software Excellence, Huawei' in pages[0]
    assert '2.66X' in pages[6] and '2.72X' in pages[7]
    t=pages[12].split('Target: QwQ-32B')[-1]
    numer=['85.00 86.79 96.95 73.32','85.03 86.88 97.00 73.36']
    for row,p in zip(numer,[t,pages[6]]):
        assert all(n in p for n in row.split())
    eps=D('.005')
    for base,limit in [('58.53 34.25 52.61 37.59','2.54'),('40.62 40.62 40.71 39.73','2.39')]:
        assert all(n in t for n in base.split())
        for row in numer:
            ratios=[(D(x)+eps)/(D(y)-eps) for x,y in zip(row.split(),base.split())]
            assert max(ratios)<D(limit)
            print('Task ratio upper bounds',*[round(x,5) for x in ratios])
    assert 'lower latency across all datasets' in pages[6]
    assert '0.840 149.19 31.92' in pages[12] and '0.910 117.36 35.47' in pages[12]
    assert '0.610 45.96' in t and '0.610 86.79' in t
    print('Math-500 extra seconds',D('35.47')-D('31.92'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260203708.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
