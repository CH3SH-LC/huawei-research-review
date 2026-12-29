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
    assert digest.hexdigest() == "e68be19370d5bfcd59cae7743c223e39a75c5edff2a58b95676d3bbd9435171f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2601.19089v1" in pages[0]
    assert 'Ascend Team, Huawei Technologies' in pages[0] and '11.1% improvement' in pages[0]
    t=pages[5]
    assert t.count('3850.2 4259.8 11.1%')==2
    for row in ['15458.9 17143.1 10.8%', '3850.2 4259.8 11.1%', '1783.1 1961.3 10.9%', '1259.8 1367.9 8.6%', '4079.6 4423.6 10.8%', '85.62 79.21 8.1%']:
        assert row in t
        b,v,r=map(D,row[:-1].split())
        e=D('.05') if v>b else D('.005')
        f=lambda x,y: 100*abs(y/x-1)
        lo,hi=sorted([f(b-e,v+e),f(b+e,v-e)])
        ok=lo<=r+D('.05') and hi>=r-D('.05')
        assert ok==(b==D('1259.8'))
        print(row,'baseline change, percent',round(f(b,v),4), 'agrees',ok)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260119089.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
