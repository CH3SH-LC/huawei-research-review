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
    assert digest.hexdigest() == "8cabaa88ae2d904dd00ef16f94dc2b99fd5e93041eadb9800c73384b6546c075"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2610.30611v1" in pages[0]
    assert 'Huawei Research Canada' in pages[0]
    assert 'penalty of T + 1 = 4' in pages[6]
    for row in ('HippoRAG2 1.83 0.68 59.50 74.50 81.70 60.40 77.40 81.70','ArchRAG 2.01 0.65 56.70 70.40 76.10 56.70 70.40 76.10'):
        assert row in pages[6]
        assert row.rsplit(' ',3)[0] in pages[18] and ' '.join(row.split()[-3:]) in pages[18]
        upper=4-sum(map(D,row.split()[-3:]))/100
        assert upper+D('.0015') < D(row.split()[1])-D('.005')
        print('MTTC upper bound', row.split()[0],upper)
    for row in ['HippoRAG2 GPT-5.2 (L) 59.50 74.50 81.70 0.68','GPT-5.4-nano (S) 54.30 71.60 79.80 0.60','GPT-5.4-nano (S) 49.80 63.80 68.70 0.57','GPT-5.4-nano (S) 60.40 80.50 92.40 0.73']:
        assert row in pages[19]
        x,y,z,m=map(D,row.split()[-4:])
        low=(x+(y-x)/2+(z-y)/3)/100
        assert low-D('.0005')>m+D('.005')
        print('MRR lower bound',row,low)
    assert 'Retention is computed as Small/Large' in pages[19]
    assert 'GraphRAG GPT-5.2 (L) 83.10 0.71 1.74 GPT-5.4-nano (S) 74.70 0.62 2.02 Retention (%) 90.30' in pages[7]
    assert 'GraphRAG GPT-5.2 (L) 61.20 77.60 83.10 0.71 1.74 GPT-5.4-nano (S) 52.10 64.40 74.70 0.62 2.02 Retention (%) 85.10 83.00 90.30' in pages[19]
    assert 100*D('74.75')/D('83.05') < D('90.25')
    print('GraphRAG %',100*D('74.70')/D('83.10'))

    assert 'The selected query is presented to the user' in pages[5]
    assert 'reveal the same sequence to all methods' in pages[6]
    assert 'all methods access the same revealed evidence' in pages[6]
    assert 'active acquisition convert newly revealed evidence' in pages[18]
    print('Compare query selection on p. 6 with shared sequence on p. 7 and attribution on p. 19.')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261030611.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
