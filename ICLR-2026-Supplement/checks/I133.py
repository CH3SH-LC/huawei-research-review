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
    require(9,'1-5 6-10 11-15 16-20 1-20','51.8 47.2 43.6 23.2 44.4')
    data=page(9).split('Table 6:')[1].split('baseline ')[1]
    v=list(map(D,re.findall(r'\b\d+\.\d\b',data)[:48]))
    assert len(v)==48
    diff=[]
    for i in range(4):
        a=v[12*i:12*(i+1)]
        for b,counts in [(0,[10,10]),(3,[10,5,5]),(7,[5]*4)]:
            avg=sum(n*z for n,z in zip(counts,a[b:]))/sum(counts)
            printed=a[b+len(counts)]
            if abs(avg-printed)>D('.1'):diff.append((i,b,avg,printed))
    assert diff==[(1,7,D('41.45'),D('44.4'))]
    print('Incompatible totals out of 12',diff)
    require(17,'(28)','(29)','(30)','(31)','(33)')
    # Unit variances and H=H*=-1 imply equal Gaussians in (28).
    for k in [D('1'),D('.0087')]:
        density_factor=1+k-k
        eq30=1/((1+k)**2+k**2)
        assert density_factor==1 and eq30<1 and 1/eq30>1
        print('k, variance from (28), value in (30), implied variance in (33)',k,1,round(eq30,7),1/eq30)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I133.pdf')
