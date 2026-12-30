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
    assert digest.hexdigest() == "073bcdb50ab8a39a130a0abe2d8b948245664e6f05f9803804df486f847af230"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 33 and "arXiv:2602.01601v3" in pages[0]
    assert 'Huawei Hong Kong Research Center' in pages[0]
    t=pages[23]
    assert 'α = 0.5, we reject H0 when pglobal < α' in t and 'α = 0.05, we do not reject' in t
    assert '0.0 0.7894 0.5 0.3964 1.0 0.2148' in t
    for a,r in [('0.5',[False,True,True]),('0.05',[False]*3)]:
        decisions=[D(x)<D(a) for x in ['0.7894','0.3964','0.2148']]
        assert decisions==r
        print('alpha',a,'reject at epochs 0, 0.5, 1',decisions)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260201601.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
