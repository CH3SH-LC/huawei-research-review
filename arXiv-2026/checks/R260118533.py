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
    assert digest.hexdigest() == "bf193d93fee962d4961a7214527446982182f45a5827b3d393895860de6bf5a6"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 19 and "arXiv:2601.18533v1" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    t=pages[16]
    assert 'all baselines by more than 2 points' in t
    x='36.7 52.3 8.7 77.7 56.2'
    y='33.1 51.0 8.5 75.9 55.3'
    assert x+' 46.3' in t and y+' 44.8' in t
    assert '72.1 69.6' in t and '73.0 70.2' in t
    a,b=[sum(map(D,s.split()))/5 for s in (x,y)]
    assert a-b+D('.10')==D('1.66')<2
    print('Five-task means',a,b,'gap',a-b)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260118533.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
