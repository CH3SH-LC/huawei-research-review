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
    assert digest.hexdigest() == "481b52c80b150831060836d0798a72b4457ae2558f06ea3cbb65bcd9c52aa022"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2601.02819v1" in pages[0]
    assert 'Huawei Inc.' in pages[0]
    assert '48.28 under both dense inference' in pages[6]
    assert 'Inference Top-K N/A 2 N/A 2 N/A 2 N/A 4 N/A 4' in pages[6]
    data=[]
    for page,n in [(6,8),(7,10)]:
        block=pages[page-1].split('gsm8k ',1)[1].split('Table '+str(page-4)+':')[0]
        values=[int(v.replace('.','')) for v in re.findall(r'\b\d+\.\d{2}\b',block)]
        assert len(values)==16*n
        bad=[]
        for j in range(n):
            col=values[j::n]
            data.append(col)
            if abs(sum(col[:-1])-15*col[-1])>15:
                bad.append(j+1)
            print('page, column, sum, mean, printed',page,j+1,sum(col[:-1])/100,sum(col[:-1])/1500,col[-1]/100)
        assert bad==([] if n==8 else [4,7,8,10])
    assert [d[-1] for d in data[4:8]]==[4828,4726,4738,4709]
    p,q=data[15],data[17]
    assert [sum(p[:-1]),sum(q[:-1])]==[73286,73390] and p[-1]>q[-1]
    # Proof by a linear combination, in hundredths of a point.
    # If all columns used the same task weights summing to one, the weighted
    # average of (task - reported average) would be within +/-1 per column.
    # Each score and each average can contribute half a unit of rounding.
    # The coefficients below were obtained by solving for nearly constant
    # row sums after omitting the first three columns, then rounding to integers.
    # They are a witness, not task weights. Direct substitution suffices.
    c=[0,0,0,-19,41,-23,24,-36,75,-68,142,-120,-136,125,14,-65,-208,257]
    z=[sum(t*(col[j]-col[-1]) for t,col in zip(c,data)) for j in range(15)]
    limit=sum(map(abs,c))
    print('minimum row, maximum permitted weighted average',min(z),limit)
    assert min(z)==9187 and limit==1353 and min(z)>limit

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260102819.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
