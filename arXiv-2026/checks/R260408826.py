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
    assert digest.hexdigest() == "774e6c26bf0d1a959f480b8e2371889f6414c0dffd84464d996d9793edc9a185"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 15 and "arXiv:2604.08826v2" in pages[0]
    assert 'Golestan Huawei' in pages[0]
    a,b=pages[8:10]
    assert 'HiF4 with nothing applied reaches 1.55%' in a
    assert 'better than NVFP4 with its own best pair, PTS and RHT (1.42%)' in a
    assert 'Bars show loss relative to the BF16 baseline; lower is better' in b
    assert 'Adding RHT takes HiF4 to 1.19%' in b
    # Read Pure FP4 (blue) and +RHT+PTS (green) in Fig. 4a for a visual cross-check.
    diff=D('1.55')-D('1.42')
    assert diff-2*D('.005')==D('.12')
    assert 'but not for HiF4 (+0.14)' in a and 'Qwen3-MoE-30B BF16 68.81 36.66' in a
    assert 'HiF4 -1.65 +0.14' in a
    print('Relative loss difference (pp)',diff,'ARC-C',D('36.66')+D('.14'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260408826.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
