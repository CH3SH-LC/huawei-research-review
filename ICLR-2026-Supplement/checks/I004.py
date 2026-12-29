"""Check the identified passages and recalculate selected values.
核对所引原文并复算所列值。See the report for interpretation and limits.
"""
from decimal import Decimal as D
from pathlib import Path
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        pages=[' '.join(p.get_text().replace('\xad','').split()) for p in doc]
    def page(n): return pages[n-1]
    def require(n,*fragments):
        for text in fragments:
            assert text in page(n), (n,text)
    def numbers(text):return [D(t) for t in text.split()]
    from fractions import Fraction as F
    require(4,'where fnorm is an L2-normalization function','fnorm(v) = v ||v||2 2')
    require(7,'Householder operator','preserves L2-norm','196 prompt pairs')
    require(5,'(5)')
    # v=(2,0), c=(1,0). The second coordinate stays zero.
    sq,unit=F(2,2**2),F(2,2)
    assert 1-2*sq**2==F(1,2) and 1-2*unit**2==-1
    print('Outputs along first axis',1-2*sq**2,1-2*unit**2)
    with fitz.open(Path(pdf).parents[1]/'supplements'/'I004.pdf')as doc:
        sm=[' '.join(p.get_text().replace('\xad','').split())for p in doc]
    assert len(sm)==45 and 'lower LPIPSe and Acce' in sm[7] and 'maintaining LPIPSu and Accu high' in sm[7]
    assert page(9).count('LPIPSe ↑LPIPSu ↓')==2
    rows=page(9).split('SD-v1.4 - -')[1].split('of unrelated concepts')[0]
    r=list(map(D,re.findall(r'0\.\d{2}',rows)))[4:]
    assert len(r)==56
    for j in [0,4]:
        vals=r[j::8];assert vals[-2]==max(vals) and min(vals)<vals[-1]
        print('LPIPS target style',j,vals)
    assert '|b| = 15, |C| = 14' in sm[4] and '210 prompt pairs' in sm[4]
    print('count difference',15*14-196)
    require(8,'Ours (clip) 31.09 13.02')
    assert 'Dot Product steering (CASteer, clip) 30.09 13.02' in sm[19]
    assert 'β=2 (clip) 31.09 13.02' in sm[20]
    print('CLIP difference',D('31.09')-D('30.09'))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I004.pdf')
