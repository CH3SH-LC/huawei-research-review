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
    assert digest.hexdigest() == "7321d6ea35869e8ed00e3cd41aca50683e8d1bb6a3e04cb8047a8c5fa2c0fb88"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2601.03320v1" in pages[0]
    assert '2012 Labs, Huawei' in pages[0]
    assert 'with respect to the Base model' in pages[7]
    for row in ('Base 13.33 12.92 41.67 7.08 3.00 15.60','GPPO 33.33 26.67 77.50 11.25 6.50 31.05↑99.4%'):
        assert row in pages[7]
        v=list(map(D,row.split('↑')[0].split()[1:]))
        assert sum(v[:-1])/5==v[-1]
    upper=100*(D('31.055')/D('15.595')-1)
    assert upper<D('99.35')
    print('GPPO gain (%)',100*(D('31.05')/D('15.60')-1),'upper bound',upper)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260103320.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
