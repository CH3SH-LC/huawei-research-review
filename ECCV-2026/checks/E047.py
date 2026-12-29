"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "40e4ffc365ce341a0ea7b5b19de7b5da7236306958de9fbc180491266c8f96ba"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    t = pages[10]
    assert '(28 tasks) (11 tasks) (11 tasks) (50 tasks)' in t
    values = list(map(D,re.findall(r'0\.\d{3}',t.split('(50 tasks)')[1])[:32]))
    rows = [values[j:j+4] for j in range(0,32,4)]
    err = D('.001')
    for i,(e,m,h,a) in enumerate(rows):
        x = (28*e+11*m+11*h)/50
        print(i+1, x, a, 'distance',abs(x-a))
        assert (abs(x-a)>err)==(i<5)
    # Let easy, middle, hard have weights u, 1-u-v, v.
    # Diffusion Policy: .380u + .033v <= .279+.001-.062 = .218
    # VPP:              .325u + .033v >= .682-.001-.493 = .188
    # Subtract the second from the first, then bound v via the second.
    rt,dp,vpp = rows[0],rows[1],rows[6]
    def form(r):
        e,m,h,a=r
        return e-m,h-m,a-m
    a,b,c = form(dp)
    f,g,j = form(vpp)
    assert b==g and a>f>0 and g>0
    umax = (c+err-(j-err))/(a-f)
    vmin = (j-err-f*umax)/g
    a,b,c = form(rt)
    assert a>0>b
    rtmax = rt[1]+a*umax+b*vmin
    print('easy max, hard min, RT-1 upper bound',umax,vmin,rtmax)
    assert rtmax < rt[-1]-err

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E047.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
