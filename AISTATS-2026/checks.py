"""Small paper-specific calculations. Run through verify.py to check sources first."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import math
import fitz

ROOT = Path(__file__).resolve().parent

def nums(values):
    return [F(s) for s in values.split()]

def avg(values):
    return sum(values,F(0))/len(values)

def pair(a,b,c,d):
    print(a,b)
    assert (a,b)==(c,d), ((a,b),(c,d))



def case_tiomoko26a():
    first=F(1+2,2)
    second=F(2**3-1,3)
    slope=first/(1+second)
    lo,hi=slope,2*slope
    var=(hi-lo)**2/12
    assert (lo,hi,var)==(F(9,20),F(9,10),F(27,1600))
    print('uniform support',lo,hi,'variance',var)
    Phi=lambda x: (1+math.erf(x/math.sqrt(2)))/2
    printed=(Phi(1)+1-Phi(-1))/2
    actual=(1-Phi(1)+Phi(-1))/2
    print('printed and actual error',printed,actual)
    assert round(printed,4)==0.8413 and round(actual,4)==0.1587
    assert math.log(9)/2>1


def case_salem26a():
    from itertools import product
    low,high=F(1,4),F(3,4)
    mid=((low,F(6,5)),(high,F(4,5)))
    def combined(q,u,a,b):
        # A policy uses (q,1-q), the comparator uses (u,1-u).
        f=(F(0),b)
        g=(a*(1-u),-a*u)
        assert all(0<=x<=1 for x in f) and all(-1<=x<=1 for x in g)
        assert g[1]<=-F(1,8)
        assert u*g[0]+(1-u)*g[1]==0
        return (1-q)*b-(1-u)*b+q*g[0]+(1-q)*g[1]
    for q in [F(0),F(1)]: # endpoints establish the affine identity
        for u,a in product((low,high),(F(1,2),F(1))):
            assert combined(q,u,a,a)==0
        assert avg([combined(q,u,a,F(1)) for u,a in mid])==F(1,20)
    for B in range(1,7):
        T=3*B
        losses=[F(1,2)]+[F(1)]*(T-2)+[F(1,2)]
        assert sum(abs(x-y) for x,y in zip(losses,losses[1:]))==1
        for pattern in product((low,high),repeat=B):
            optima=[z for v in pattern for z in (low,v,high)]
            assert 2*sum(abs(x-y) for x,y in zip(optima,optima[1:]))==2*B-1
        assert B*F(1,20)==F(T,60)
    print('Block lower bound 1/20. Per-round lower bound 1/60.')
    T=10**8
    mu=eta=F(1,324*10**4)
    omega=math.log(10**4)+3*eta+mu/2+9
    print('Lemma 3: threshold and positive-probability value',omega,float((T-1)*mu))
    assert eta*omega**2<1 and (T-1)*mu>omega
