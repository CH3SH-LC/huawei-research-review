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
    import math
    from collections import Counter
    require(5,'Our first main result','autoregressive training maximises both','Theorem 4.2')
    require(16,'(17)','(22)','(23)','DKL')
    p=[.5,.5];q=[.75,.25]
    term22=sum(x*math.log(y)for x,y in zip(p,q))
    term23=sum(x*math.log(x)for x in p)
    kl=sum(x*math.log(x/y)for x,y in zip(p,q))
    assert math.isclose(term23-term22,kl)and kl>0
    print('Eq. 22, Eq. 23, omitted KL (nats)',term22,term23,kl)
    def mi(u,v):
        n=len(u);a=Counter(u);b=Counter(v);joint=Counter(zip(u,v))
        return sum((m/n)*math.log(n*m/(a[x]*b[y]))for (x,y),m in joint.items())
    x=[0,0,1,1];y=[0,1,0,1];c0=[0]*4
    assert mi(c0,y)==mi(x,y)==0 and mi(c0,x)==0 and math.isclose(mi(x,x),math.log(2))
    print('I(X;constant), I(X;X), optimal log likelihood under either representation',mi(c0,x),mi(x,x),-math.log(2))
    require(4,'Definition 4.2','Definition 4.3')
    u=[0,0,1,1];a=u;b=[1-i for i in u]
    assert a!=b and [1-i for i in b]==a
    print('Two distinct invertible representations',a,b)
    require(9,'Table 2: Top-k','Table 3: Ablation over recent-step','Table 6.2')
    require(18,'Table D.1 shows parameter counts','Table 4: Cache-Processor')
    assert page(9).count('Table 6.2')==2 and page(18).count('Table D.1')==1
    assert all('Table 6.2:'not in p and 'Table D.1:'not in p for p in pages)
    print('Unmatched table labels on pp. 9 and 18',2+1)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I050.pdf')
