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
    assert digest.hexdigest() == "b56cada8e5663bb647a7d86a056154fdca082d876afd153ff8946f29ff884b26"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2601.20234v2" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    assert 'GQA 0.762 0.704 0.396 0.775 0.690 0.417' in pages[6]
    assert 'MLA 0.762 0.704 0.396 0.776 0.691 0.417' in pages[6]
    assert 'GQA 4.36 G 63.94 MB' in pages[7] and 'MLA 276.25 M 15.98 MB' in pages[7]
    assert 'non-dominated solutions on the Pareto frontier' in pages[8]
    margins=(D('.691')-D('.690'),D('4.36')*1000-D('276.25'),D('63.94')-D('15.98'))
    assert margins[0]>=D('.001') and margins[1]>D('5.005') and margins[2]>D('.01')
    print('MLA advantage over GQA (GAUC, M MACs saved, MB saved)', *margins)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260120234.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
