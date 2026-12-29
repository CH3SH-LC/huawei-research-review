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
    require(5,'LSFT = −E')
    require(6,'LRL = −E','L = −E','[LSFT + λ · LRL] . (5)')
    require(19,'Joint Optimization: Total loss: L = LSFT + λLRL','θ ←θ −η∇θL')
    f,g,w=numbers('2 1 .5')
    assert f+w*g==D('2.5')
    print('Equation 5, Algorithm 2',-(f+w*g),f+w*g)
    require(17,'−τ(|Blabel| + |Bgen| −2|M|) min(|Blabel|, |Bgen|)')
    require(18,'IoU threshold τ','penalty coefficient γ','−γ(|Blabel| + |Bgen| −2|M|) max(1, min(|Blabel|, |Bgen|))')
    tau,gamma=numbers('.5 .2')
    assert tau!=gamma
    print('One unmatched region, score 1, denominator 1',1-tau,1-gamma)
    print('Empty-set denominators',min(0,1),max(1,min(0,1)))
    assert sum(len(re.findall(r'\bALG\b',s))for s in pages)==2
    require(23,'The ALG framework','ALG-powered robots')

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I092.pdf')
