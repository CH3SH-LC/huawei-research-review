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
    require(1,'Xiaojun Meng4, Jiansheng Wei4','4Huawei Large Model Data Technology Lab')
    require(4,'µp + xi := µp + α','U(xi) = W2(µp, ν) −W2','D(xi) = W2(µp + xi, µp) (7)','DUE(xi) = D(xi) U(xi) (8)')
    require(4,'5: Calculate D(xi) = W2(µp + xi, ν) 6: Calculate U(xi) = W2(µp + xi, ν) −W2(µp, ν) 7: DUE(xi) = D(xi)/U(xi)')
    require(5,'Algorithm 2: Gradient-Based DUE Computation')
    points=numbers('0 1 1.8')
    P=numbers('0.98 0.01 0.01')
    T=numbers('0 1 0')
    def cost(u,v,power):
        # One-dimensional optimal coupling for a convex cost: match sorted masses.
        assert sum(u)==sum(v)==1
        u,v=list(u),list(v)
        value=D(0)
        for i,s in enumerate(points):
            for j,t in enumerate(points):
                mass=min(u[i],v[j])
                value+=mass*abs(s-t)**power
                u[i]-=mass
                v[j]-=mass
        assert sum(u)==sum(v)==0
        return value
    for power in (2,1):
        a2=cost(P,T,power)
        if power==2:assert a2==D('0.9864')
        result=[]
        for index in [1,2]:
            Q=[p*D('0.99') for p in P]
            Q[index]+=D('0.01')
            b2=cost(Q,T,power)
            c2=cost(Q,P,power)
            if power==2:
                assert b2==numbers('0.976536 0.982936')[index-1]
                assert c2==numbers('0.009864 0.016136')[index-1]
            a,b,c=a2.sqrt(),b2.sqrt(),c2.sqrt()
            assert a>b>0 and c>0
            eq,alg=c/(a-b),b/(b-a)
            print('cost exponent',power,'x',points[index],'a²,b²,c²',a2,b2,c2,'scores',eq,alg)
            result.append((eq,alg))
        assert result[0][0]<result[1][0] and result[0][1]>result[1][1]

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A010.pdf')
