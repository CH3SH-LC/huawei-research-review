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
    assert digest.hexdigest() == "c6b00f0977ae4a3541db375299f7de2ad2b1d94fc98db86557bb6634d23b8496"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2605.13907v1" in pages[0]
    assert '1 Huawei 2 The University of Hong Kong' in pages[0]
    assert 'matching or exceeding BF16 on 11 of 12' in pages[7]
    assert 'Olympiad on Qwen3-8B, Sudoku on Qwen3.5-9B' in pages[7]
    pairs=[('89.84 76.80 36.70 68.50 48.80 38.28','89.99 77.00 43.33 69.75 48.20 39.10'),
           ('92.57 83.20 69.50 74.20 51.30 89.84','91.74 85.60 73.33 75.50 50.80 89.45')]
    changes=[]
    for base,ais in pairs:
        assert 'RL (BF16) BF16 '+base in pages[7] and 'AIS (Ours) FP8 '+ais in pages[7]
        changes += [D(b)-D(a) for a,b in zip(base.split(),ais.split())]
    assert sum(t>0 for t in changes)==8
    assert [z for z in changes if z<0]==list(map(D,'-.60 -.83 -.50 -.39'.split()))
    assert 'drops AIME25 accuracy on Qwen3-8B by 6.63%' in pages[1]
    assert 'from 36.70% to 26.81%' in pages[7] and '+6.63% on AIME25 (Qwen3-8B)' in pages[18]
    assert D('36.70')-D('26.81')==D('9.89') and changes[2]==D('6.63')
    print('Table 1 AIS minus BF16 in points',changes,'FP8 relative drop %',100*9.89/36.70)
    assert '1.5 to 2.76×' in pages[0] and '1.5–2.76×' in pages[8]
    assert '1.16–1.35×' in pages[8] and '1.13× and 1.28×' in pages[8]
    assert max(1.13,1.16,1.28,1.35)<1.5

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260513907.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
