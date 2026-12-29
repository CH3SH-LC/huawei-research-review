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
    assert digest.hexdigest() == "ed10a57fda0265c5248cc90666f67b9c3a1a8dbb8d2fc868b1c3c5f63931c0eb"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2512.03377v2" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0] and 'Hanting Chen' in pages[0]
    s = pages[5]
    assert 'SciQ (+6% on 70M)' in s
    rows = s.split('SciQ Avg. 70M Pythia ')[1].split(' 160M Pythia')[0].split(' Nexus (Ours) ')
    a, b = [list(map(D, row.split())) for row in rows]
    assert len(a) == len(b) == 7 and a[-1] < b[-1]
    x, y = a[5], b[5]
    assert (x,y) == (D('.615'),D('.685'))
    print('percentage points', (y-x)*100, 'relative %', (y-x)*100/x)
    for eps in [D('-.0005'),D('.0005')]:
        delta = 100*((y+eps)-(x-eps))
        rel = delta/(x-eps)
        print('boundary', delta, rel)
        assert round(delta) == 7 and round(rel) in (11,12)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R251203377.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
