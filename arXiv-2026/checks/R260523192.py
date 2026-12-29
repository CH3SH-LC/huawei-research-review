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
    assert digest.hexdigest() == "1370d05539b263b8eed17d337ce091ee014ce6b2745a8ad18d49cc917fd45c95"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 13 and "arXiv:2605.23192v2" in pages[0]
    assert 'Huawei, China' in pages[0]
    assert 'random sampling or selecting the temporal center frame consistently degrades performance across all metrics' in pages[6]
    assert 'Background Motion Aesthetic' in pages[8]
    assert 'Random Keyframe 21.28 / 16.44 0.9108 0.9256 0.9818' in pages[8]
    assert 'FULL (SiamRPN Tracker) 22.87 / 16.78 0.9162 0.9318 0.9810' in pages[8]
    gap=D('.9818')-D('.9810')
    assert gap-D('.0001')>0
    print('Motion advantage for random selection',gap)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260523192.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
