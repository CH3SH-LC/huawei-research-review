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
    require(1,"Huawei Lagrange Mathematics and Computing Research Center")
    require(23,"IMO-FORMALIZED (N = 223)","Question-type 51.6 %; Assertion-type 48.4 %.")
    require(31,"111 assertion problems out of 223","80 compile under pass@1 for both systems","30 pairs uniformly at random")
    def pct(n): return round(100*D(n)/223,1)
    answers=[n for n in range(224) if pct(n)==D("48.4")]
    assert answers==[108] and pct(223-108)==D("51.6")
    assert pct(111)==D("49.8")
    print("Assertion count compatible with C.1",answers,"E.1 share",pct(111),"difference",111-answers[0])

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260935790.pdf')
