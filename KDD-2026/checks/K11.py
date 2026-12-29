# When Hard Negatives Hurt: Bridging the Generative-Discriminative Gap in Hard Negative Synthesis for Retrieval
# https://arxiv.org/pdf/2606.01304v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K11.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='035a7c744296bb61335fe71538ce4709c5ae34e79c7f6d6c69f9f57cd6c3c339'
with fitz.open(p) as pdf:
 assert len(pdf)==15
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 13, 14]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '0.1 (59.02)' in page(13)
assert all(x in page(14) for x in ('Entropy loss weight 𝜆 0.05','𝜆= 0.1) are selected','57.92 58.14 59.02 57.69'))
print('Difference',round(59.02-58.14,2))

# 补充核验 / Additional checks for the same source file.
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
    assert digest.hexdigest() == "035a7c744296bb61335fe71538ce4709c5ae34e79c7f6d6c69f9f57cd6c3c339"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 15 and "arXiv:2606.01304v2" in pages[0]
    assert 'dong.kuicai@huawei.com Huawei Technologies Co., Ltd.' in pages[0]
    assert 'monotonically with the ratio' in pages[7]
    assert 'improves monotonically' in pages[8]
    assert '𝜆= 0.1 fixed' in pages[7]
    assert '𝜆= 0.1' in pages[13] and 'Entropy loss weight 𝜆 0.05' in pages[13]
    with fitz.open(pdf) as doc:
        rects = [p['rect'] for p in doc[8].get_drawings()]
    points = sorted(((r.x0+r.x1)/2,(r.y0+r.y1)/2) for r in rects
                    if 78<r.x0<175 and 94<r.y0<185 and 3<r.width<3.2 and 3<r.height<3.2)
    assert len(points)==6
    grid = sorted(set(round(r.y0,3) for r in rects if 76<r.x0<77 and
                      174<r.x1<175 and r.height<.01 and 149<r.y0<165))
    assert len(grid)==2
    for i in [1,2]:
        x,y=points[i]
        pct=100*(x-points[0][0])/(points[-1][0]-points[0][0])
        score=58-(y-grid[0])/(grid[1]-grid[0])
        assert abs(pct-[0,10,25][i])<.1
        assert abs(score-[0,57.63,57.09][i])<.02
        print('Approximate % and score:',round(pct,2),round(score,2))
    assert points[1][1]<points[2][1]
    print('Entropy loss weight: 0.1 and 0.05')

if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K11.pdf')

    src=Path(__file__).resolve().parents[1]/'originals'/'K11.pdf'
    with fitz.open(src) as doc:
        text=[' '.join(g.get_text().split()) for g in doc]
    assert 'weakens from 0.73 to 0.24' in text[3]
    assert '−0.73' in text[4] and '−0.24' in text[4] and 'less antagonistic' in text[4]
