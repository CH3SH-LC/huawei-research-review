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
    require(3,'Definition 1 (Mixed policy scope)','set of intervenable variables and the set of contextual variables')
    require(16,'57 contextual and 29 intervenable variables')
    require(17,'purely contextual variables Cti and Xtj','(X1, X2, Xt1:27; C0:6, Ct1:50)')
    assert 7+50==57 and 2+27==29 and 7+50+27==84
    print('Intervention and context as listed',2+27,7+50)
    print('Exclusive reassignment',2,7+50+27)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I096.pdf')
