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
    require(5,'with the sole ex- ception of the HumanEval benchmark')
    require(6,'HotpotQA DROP HumanEval MBPP GSM8K MATH')
    v=list(map(D,re.findall(r'(?<!\d)\d{2}\.\d(?!\d)',page(6).split('Table 1:')[0])))
    assert len(v)==9*7
    for j,name in enumerate('HotpotQA DROP HumanEval MBPP GSM8K MATH'.split()):
        col=v[j::7];base=max(col[:-1]);diff=col[-1]-base
        assert diff>D('.1')
        if name=='HumanEval':assert diff==D('.8') and col[:-1].count(base)==2
        print(name,base,col[-1],diff)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A037.pdf')
