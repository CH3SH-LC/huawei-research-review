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
    assert digest.hexdigest() == "fb0ade3b629f23ac584f6618a940fd5fc92936c58596d37c0eec32cd4ad8c692"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 16 and "arXiv:2605.15609v1" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    assert 'LoPA k=5 in aggressive mode loses only 2.0 points on GSM8K' in pages[7]
    assert '11.6 points on HumanEval' in pages[7]
    with fitz.open(pdf) as doc:
        paths=doc[5].get_drawings()
    def marker(lo,hi,top,bottom,rgb,n):
        hits=[o['rect'] for o in paths if o['fill'] and lo<o['rect'].x0<hi and top<o['rect'].y0<bottom and (len(o['items'])==n or n==4 and len(o['items'])==1 and o['items'][0][0]=='re') and all(abs(u/255-v)<.001 for u,v in zip(rgb,o['fill']))]
        assert len(hits)==1, hits
        return (hits[0].y0+hits[0].y1)/2
    gray=(140,140,140)
    red=(192,48,48)
    assert 428<marker(460,464,426,430,gray,6)<430
    assert 440<marker(365,369,438,442,red,4)<442
    for lo,hi,span,label in [(129,239,2.5,'GSM8K'), (393,502,10,'HumanEval')]:
        ticks=sorted(r.y0 for r in (o['rect'] for o in paths) if abs(r.x0-lo)<.5 and abs(r.x1-hi)<.5 and 340.1<r.y0<411 and r.height<.005)
        assert len(ticks)==6
        greedy=marker(lo,hi,340,411,gray,6)
        lopa=marker(lo,hi,340,411,red,4)
        scale=span/(ticks[-1]-ticks[0])
        drop=(lopa-greedy)*scale
        print(label,greedy,lopa,ticks,'drop (pp)',drop)
        if label=='GSM8K':
            assert .98<drop<.99 and drop+3*scale<1.1
        else:
            assert round(drop,1)==11.6

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260515609.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
