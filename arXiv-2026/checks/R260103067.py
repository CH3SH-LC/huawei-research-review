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
    assert digest.hexdigest() == "e8aa67b0d1a6bdf65a78fbc9aa00c098e186e41066383d575fd10d8cd7866ca5"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2601.03067v1" in pages[0]
    assert 'Huawei Technologies' in pages[0] and 'improves the token throughput' in pages[0]
    assert 'increased throughput' in pages[8]
    assert 'overall serving throughput and request completion time reduced substantially' in pages[8]
    with fitz.open(pdf) as doc:
        p=doc[9]
        ticks={s:(y+b)/2 for x,y,a,b,s,*_ in p.get_text('words') if 318<x<370 and 238<y<395}
        lines=[]
        for g in p.get_drawings():
            if not (340<g['rect'].x0<355 and 255<g['rect'].y0<270): continue
            pts=sorted({(q.x,q.y) for cmd in g['items'] if cmd[0]=='l' for q in cmd[1:]})
            if len(pts)==5 and pts[-1][0]>500: lines.append(pts)
        pts,=lines
        ratios=[1+0.4*(ticks['1.0']-y)/(ticks['1.0']-ticks['1.4']) for x,y in pts]
        assert ratios[0]<1<min(ratios[1:]) and abs(ratios[-1]-1.4)<.02
        print('Approximate Figure 7(d) ratios using tick label centres',*[round(v,2) for v in ratios])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260103067.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
