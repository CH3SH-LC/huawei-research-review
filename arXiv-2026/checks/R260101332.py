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
    assert digest.hexdigest() == "3e13c0a4ed0f651cc8657cefd3353285a31d9e70782fd76bf0e89e411df856be"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 17 and "arXiv:2601.01332v1" in pages[0]
    assert 'Ascend Team, Huawei Technologies' in pages[0]
    assert 'verifier-based DVTS at K=4 reaches 24.73%' in pages[11] and 'K=2 (18.28%)' in pages[11]
    a='4 12.90 24.73 11.83 11.83 12.90 16.13'
    b='2 15.05 18.28 13.98 13.98 13.98 15.05'
    assert a in pages[7] and '50B '+b in pages[7]
    x,y=[list(map(D,row.split())) for row in (a,b)]
    gaps=[x[j]-y[j] for j in [2,4,5]]
    assert gaps[0]>0>max(gaps[1:])
    print('Pass@K, DVTS Naive, DVTS Weighted (pp)',*gaps)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260101332.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
