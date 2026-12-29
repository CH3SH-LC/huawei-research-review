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
    assert digest.hexdigest() == "6f897fe5bc6e4685f598f0756e101da17ac9c528b382d846a07f2a44d4058cc7"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 22 and "arXiv:2602.03589v1" in pages[0]
    assert 'Noah’s Ark Lab, Huawei' in pages[0]
    assert 'Fps NV mIoU R@0.3 R@0.5 R@0.7 Acc Score 64 1 24.15 33.05 24.84 25.71' in pages[8]
    gap=D('25.71')-D('24.84')-2*D('.005')
    assert gap>0
    print('Minimum recall inversion on a common sample (pp)',gap)
    assert '[13.013, 13.981]' in pages[20] and '[13.013.13.981]' in pages[20]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260203589.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
