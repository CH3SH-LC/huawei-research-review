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
    assert digest.hexdigest() == "4eacc2323b39487fb66c2876c3f778cd22191e717252b63e2177ed05a7d45f22"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2602.12635v3" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    assert 'Accuracy Loss' in pages[17].split('Table 8:')[0]
    table,caption=pages[18].split('Table 9:',1)
    assert 'Accuracy Loss' in caption and 'Accuracy Loss' not in table
    assert 'Code Completion Average' in table
    row='42.42 29.50 23.09 29.99 67.89 4.40'
    assert 'BF16 - '+row+' 33.93' in table
    avg=sum(D(x)*w for x,w in zip(row.split(),[4,4,4,4,3,2]))/21
    print('Compatible weighted average',avg)
    assert round(avg,2)==D('33.93')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260212635.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
