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
    require(5,'Joint Train ECCV 24 Grounding Dino 57.2','GCD AAAI 25 Grounding Dino 46.7 63.9 50.8 29.7 49.9 61.6 8.5 14.8%')
    require(6,'absolute mAP Gap','relative mAP Gap')
    a,b,d,r=numbers('57.2 46.7 8.5 14.8')
    u=D('.05')
    lo,hi=100*(1-(b+u)/(a-u)),100*(1-(b-u)/(a+u))
    assert a-b-2*u>d+u and lo>r+u
    assert 100*(d-u)/(d+b)>r+u
    print('AP gap',a-b,'relative %',round(100*(1-b/a),4),'bounds %',round(lo,4),round(hi,4))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A034.pdf')
