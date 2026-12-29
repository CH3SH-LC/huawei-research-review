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
    require(8,'further extending the lead over MiGPO','53.6±1.8','67.2±3.1','70.8±0.9','64.6±1.2','66.7±1.2')
    t=page(8)
    v=[]
    for label in ['MiGPO','GRPO+ProAS','DAPO+ProAS','GiGPO+ProAS']:
        pairs=re.findall(re.escape(label)+r' ((?:[0-9.]+±[0-9.]+(?: \*)? (?:(?:\S+×\*?|–) )?){8,9})',t)
        assert len(pairs)==2,(label,pairs)
        v.append([D(re.findall(r'(\d+\.\d+)±',line)[-1]) for line in pairs])
    a,b=[max(c[i] for c in v[1:])-v[0][i] for i in (0,1)]
    assert (a,b,a-b)==(D('13.1'),D('3.6'),D('9.5'))
    assert v[1][0]-v[0][0]>b+D('.2')
    print('SR',v,'margins',a,b,'change',b-a)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261018683.pdf')
