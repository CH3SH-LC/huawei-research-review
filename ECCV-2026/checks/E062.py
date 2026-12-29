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
    assert digest.hexdigest() == "a760c304ad8fce960cda08f9c48893b8c39f18ec94783933a4d449ea6ae585d4"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==17 and 'Huawei' in pages[0]
    assert 'average of the absolute values of differences for each of the four metrics' in pages[2]
    assert 'reduced the average GAP for all baselines' in pages[8]
    def token(v):
        n = D(v)
        return n, D(5).scaleb(n.as_tuple().exponent-1)
    def parser():
        for i,p in enumerate((9,9,10,10,11),1):
            t = pages[p-1].split('Table '+str(i)+':')[1].split('Table '+str(i+1)+':')[0]
            blocks = t.split('Retrain ')[1:]
            assert len(blocks)==(2 if i<5 else 1)
            for j,block in enumerate(blocks,1):
                before,*rows = re.split(r' (WS|GA|IU|FF|FT) (?=\d)',block)
                ref = [token(v) for v in re.findall(r'\d+\.\d+',before)]
                assert len(ref)==10
                for m,body in zip(rows[::2],rows[1::2]):
                    data = [token(v) for v in re.findall(r'\d+\.\d+',body)[:18]]
                    assert len(data)==18
                    vals,paren = data[:16:2],data[1:16:2]
                    out = []
                    for mode in (0,1):
                        diffs = [abs(vals[k][0]-ref[k][0]) for k in range(mode,8,2)]
                        err = sum(vals[k][1]+ref[k][1] for k in range(mode,8,2))/4
                        raw = sum(diffs)/4
                        printed,radius = data[16+mode]
                        parmean = sum(v for v,_ in paren[mode::2])/4
                        bad = abs(printed-raw)>err+radius
                        out.append((printed,raw,err,bad,parmean))
                    yield i,j,m,*out
    records=list(parser())
    total=swaps=0
    for i,j,m,a,b in records:
        flip = a[0]>b[0] and a[1]+a[2]<b[1]-b[2]
        total += a[3]+b[3]
        swaps += int(flip)
        if a[3] or b[3]:
            print(i,j,m,*[tuple(str(z) for z in side) for side in (a,b)],flip)
    print(len(records),total,swaps)
    assert len(records)==42 and (total,swaps)==(16,8)
    for i,want in enumerate((6,7,0,3,0),1):
        assert sum(a[3]+b[3] for n,j,m,a,b in records if n==i)==want
    below=sum(side[3] and side[0]<side[1] for *_,a,b in records for side in (a,b))
    print('Below lower bound',below)
    assert below==15

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E062.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
