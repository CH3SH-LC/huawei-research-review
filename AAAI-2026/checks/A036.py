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
    require(6,'50-60% compared to the second-best','across all test instances of varying sizes')
    v=list(map(D,re.findall(r'0\.\d{3}',page(6).split('Table 2:')[0])))
    assert len(v)==70
    u=D('.0005')
    for j,n in enumerate((50,100,200,500),1):
        a=v[j:35:5];assert min(a)==a[-1]
        ref=min(a[:-1]);x=a[-1]
        lo=100*(1-(x+u)/(ref-u));hi=100*(1-(x-u)/(ref+u))
        print('TSP',n,ref,x,round(100*(1-x/ref),3),'%',round(lo,3),round(hi,3))
        if j==1:assert lo<=50<=hi
        else:assert hi<[0,0,39,29,30][j]
    b=v[38::5]
    assert b[-2]==min(b)==D('.173') and b[-1]==D('.180')
    print('CVRP 200',b[-2],b[-1])

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A036.pdf')
