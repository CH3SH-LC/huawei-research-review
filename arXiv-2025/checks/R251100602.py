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
    from hashlib import sha256
    assert sha256(Path(pdf).read_bytes()).hexdigest()=='4e0505c875a8b8c10b22b1c4a304b12199a5ad527256c0bb85a7e64ec6dea5dc'
    require(1,'Pavlos Vougiouklis','Huawei Technologies Research & Development (UK) Limited')
    require(3,'count(a∗)','The solve rate quantifies answer reliability')
    require(5,'Each experiment is run with three random seeds.')
    require(8,'we sample 300 problems','8 responses per problem','the agreement between','majority answer and our reference answer')
    rows=re.findall(r'OpenSIR(0\.[531])\s+(\d+\.\d\d)\s+(\d+\.\d\d)\s+(\d+\.\d\d)',page(8))
    assert len(rows)==3
    def possibilities(n,value):
        # A two-decimal percentage permits +/-0.005 percentage points.
        # Keep either side at a tie to be conservative about rounding rules.
        target=F(value)*n/100
        slack=F(n,20000)
        return [x for x in range(n+1) if abs(x-target)<=slack]
    for n in [300,900]:
        for label,math_accuracy,v,s in rows:
            allowed=possibilities(n,v)
            assert allowed==[]
            print('Validity',label,'n',n,'count',float(F(v)*n/100),'tolerance',float(F(n,20000)),'possible integers',allowed)
            if n==900:
                solve=possibilities(8*n,s)
                assert solve
                print('Solve rate',label,'compatible count(s) out of 7200',solve)
    require(16,'adds 10 new employees every quarter','fixed percentage increase','starting with 10%','first 2 years','Solution (Incorrect)','Figure 8: A valid arithmetic problem')
    require(22,'logically sound, clearly stated','contradictions','ambiguities')
    constant=8*10
    geometric=sum(10*F(11,10)**i for i in range(8))
    earlier=geometric*F(11,10)
    assert constant==80 and constant<geometric<earlier
    print('New hires over eight quarters:',constant,float(geometric),float(earlier))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R251100602.pdf')
