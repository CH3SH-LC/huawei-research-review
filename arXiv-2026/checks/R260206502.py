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
    assert digest.hexdigest() == "73eced1ccb15059945437039d25c6780786817f6dc91559197e4e9732b99fd92"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 23 and "arXiv:2602.06502v1" in pages[0]
    assert 'Huawei' in pages[0] and '95% of requests' in pages[12]
    with fitz.open(pdf) as doc:
        p=doc[13]
        def cx(label,top,bottom):
            xs=[(x+a)/2 for x,y,a,b,t,*_ in p.get_text('words') if t==label and x<310 and top<y<bottom]
            v,=xs
            return v
        for k,n in [('1','21'),('2','3979')]:
            assert abs(cx(k,135,148)-cx(n,80,135))<5
    assert '500 requests' in pages[16] and '4,000' in pages[16]
    assert all(x in pages[18] for x in ['16B per block','9,632','146.2 KB','4.57MB'])
    print('Two blocks (%)',100*3979/4000,'after warm-up at least',100*3479/3500)
    n=9632*16
    print('bytes',n,'KiB',n/1024,'32 instances (MiB)',32*n/2**20)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260206502.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
