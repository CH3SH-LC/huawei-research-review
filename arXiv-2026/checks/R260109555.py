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
    assert digest.hexdigest() == "3b19ddc7424b9e5ac6277164a4d4791e5b856fd6bd770972fd1415cce7a9beb5"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 16 and "arXiv:2601.09555v1" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    scores='53.84 80.26 77.27 80.03 71.82 72.64'
    for p in (4,15):
        assert scores+' 98.43' in pages[p] and scores+' 97.95' in pages[p]
        assert '73.80 100.00' in pages[p]
    for p in (5,14):
        assert '58.54 95.84' in pages[p] and '61.40 100.00' in pages[p]
    assert '80.68 99.00' in pages[12] and '81.58 100.00' in pages[12]
    eps=D('.005')
    for x,b,r in [('72.64','73.80','97.95'),('58.54','61.40','95.84'),('80.68','81.58','99.00')]:
        a,y,q=map(D,(x,b,r))
        lo,hi=100*(a-eps)/(y+eps),100*(a+eps)/(y-eps)
        assert lo>q+eps or hi<q-eps
        print('recovery',100*a/y,'range',lo,hi,'reported',r)
    # Rounding both copies of a per-task score can mask at most 0.01.
    assert '55.20 79.63 79.15 81.07 73.95' in pages[4]
    assert 100*D('.01')/(D('55.20')-eps)<D('.47')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260109555.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
