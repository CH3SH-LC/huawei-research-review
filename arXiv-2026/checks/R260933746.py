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
    from fractions import Fraction as Fr
    require(8,'constants in Appendix C','tdense','tpq')
    require(9,'fitted constants in Appendix C')
    require(15,'COST MODEL, FITTED CONSTANTS AND INDEX BUILD')
    require(16,'shared a, per-model d0 and F','0.998','0.985','57K and 67K','100K and 217K')
    require(17,'Index build.','D POSITION IN THE RETRIEVAL')
    raw=page(18).split('Table 8:')[0]
    pairs=re.findall(r'(?:copy|paged) (\d+\.\d+) / (\d+\.\d+)',raw)
    assert len(pairs)==17
    print('Measured / modeled pairs:',pairs)
    # Illustrative, dimensionless, K as one length unit.
    def case(d0,F,a,c,G=4,H=8,L=128):
        return Fr(F-d0,H*(a-c*G)),Fr(a,c*G),Fr(d0+a*H*L,F+c*H*G*L),d0+a*H*L
    x=case(10,12778,40,3); y=case(110,12878,40,3); z=case(20,25556,80,6)
    assert x[:2]==y[:2] and x[0]==57 and x[2]!=y[2]
    assert x[:3]==z[:3] and z[3]==2*x[3]
    print('Break-even, asymptote, finite ratio, dense time:',x,y,z)
    print('Inspect the appendix on pages 15–17 for coefficient values.')

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260933746.pdf')
