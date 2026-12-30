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
    assert digest.hexdigest() == "4e8830a970ef172ae3789b579580e2be1778fb74739ff5045a24c0dcbfed9a2f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 30 and "arXiv:2602.01626v1" in pages[0]
    assert 'Huawei' in pages[0] and 'average per-user performance improvement' in pages[6]
    assert 'FedHeNN' in pages[7] and '+26.70 +0.96 -0.41' in pages[7]
    cells=[tuple(map(D,t)) for t in re.findall(r'(\d+\.\d+)±\s*(\d+\.\d+)',pages[7])]
    assert len(cells)==182
    def inspect(comparison,x,y,reported,floor):
        print(comparison)
        n=len(x)
        assert n==len(y)
        eps=D('.005')
        def mean(delta):
            return sum(100*((a+delta)/(b-delta)-1) for (a,s),(b,t) in zip(x,y))/n
        low,high=mean(-eps),mean(eps)
        penalty=sum(100*(s+eps)*(t+eps)/(b-eps)**2 for (a,s),(b,t) in zip(x,y))/n
        print('Per-user gains (%)',*[round(100*(a/b-1),3) for (a,s),(b,t) in zip(x,y)])
        sx=sum(a for a,s in x)
        sy=sum(b for b,t in y)
        print('mean gain (%)',mean(0),'difference from label (pp)',mean(0)-reported)
        print('raw point gap',(sx-sy)/n,'ratio of means gain (%)',100*(sx/sy-1))
        print('rounding interval (%)',low,high,'conditional matched-run minimum (%)',low-penalty)
        assert low-penalty>floor>reported+eps
    x,y=cells[2:54:9],cells[8:54:9]
    assert [a for a,s in x]==list(map(D,'41.27 45.87 48.23 24.10 24.83 41.63'.split()))
    assert [a for a,s in y]==list(map(D,'42.17 43.67 42.93 24.77 24.70 43.77'.split()))
    inspect('Pascal VOC: FedHeNN',x,y,D('-.41'),D('1.30'))
    assert '+14.39' in pages[7]
    inspect('Setup2: FedMuscle',cells[162::2],cells[163::2],D('14.39'),D('15.84'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260201626.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
