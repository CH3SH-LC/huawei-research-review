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
    assert digest.hexdigest() == "918f5a68179f7d2bb3fc4b0037979b660736e96117b99f2da887bb0aba9375f6"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 21 and "arXiv:2605.30359v2" in pages[0]
    assert 'Huawei Hong Kong' in pages[0]
    assert 'arithmetic mean speedup' in pages[6] and 'mean speedup computed over correct kernels only' in pages[6]
    assert 'AutoTriton Init. 86% 17 1.30 0.37 97% 71 1.08 1.17' in pages[6]
    assert 'from 1.08× to 1.17×' in pages[8]
    for name in ['Conv-centered 14','Matmul-centered 12','Mixed reduction 43','Reduction-dominated 31']:
        assert name in pages[7]
    n=14+12+43+31
    assert n==100
    low=97*(D('1.17')-D('.005'))
    high=n*(D('1.08')+D('.005'))
    assert low>high
    print('Correct-task sum at least',low,'all-task sum at most',high)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260530359.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
