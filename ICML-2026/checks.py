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

def meancheck(values,reported):
    mean=avg(nums(values))
    tolerance=F(1,10**len(reported.split('.')[1]))
    print("unweighted",float(mean),"printed",reported,"gap",float(mean-F(reported)))
    assert abs(mean-F(reported))>tolerance


def case_223():
    def path(n):
        deg=[1]+[2]*(n-2)+[1]
        return avg([4-a-b for a,b in zip(deg,deg[1:])])
    assert (path(3)-path(4))/2==F(1,6)
    for K in (0.5,1,9):
        s=math.sqrt(K)
        x=[(s*math.cosh(i/s),s*math.sinh(i/s)) for i in range(4)]
        for i,j in combinations(range(4),2):
            a,b=x[i]
            c,d=x[j]
            assert abs(s*math.acosh((a*c-b*d)/K)-(j-i))<1e-10
    print("lower-bound multiplier",F(1,6),"distortion",0)


def case_379():
    for e in (4,8,10):
        n=2**e
        B=n//2
        assert n//B-2==0
        count=sum(math.comb(n,j) for j in range(B+1))
        ratio=math.log2(count)/(B*e)
        assert ratio<=2/e
        print(n,ratio,2/e)
    for n in (4,8,16):
        for q in range(n):
            for blocks in [[range(n//2),range(n//2,n)],[[0]*(n//2),[1]*(n//2)]]:
                enc=[sum(1<<i for i in set(block)) for block in blocks]
                assert any((u>>((-q)%n))&1 for u in enc)==any((q+x)%n==0 for block in blocks for x in block)


def case_489():
    A=[[1,1,0,0,0,0],[0,0,1,1,0,0],[0,0,0,0,1,1]]
    P=[[F(sum(row[i]*row[j] for row in A),2) for j in range(6)] for i in range(6)]
    assert P[0][1]!=P[0][2]
    assert all(sum(x*x for x in row)==F(1,2) for row in P)
    assert all(sum(P[i][k]*P[k][j] for k in range(6))==P[i][j] for i in range(6) for j in range(6))
    print(P)


def case_995():
    p=F(1,4)
    dp=p*(1-p)
    hi,lo,same=F(4,5)*F(2,3),F(1,5)*F(1,3),F(1,4)
    batch=-(hi+lo-2*same)*(1-2*p)*dp
    individual=dp*((1-p)*(same-lo)+p*(hi-same))
    pair(batch,individual,-F(3,320),F(5,128))
    print(dp,dp/2,individual-batch,F(2,64))
    assert dp>0 and batch<0 and individual-batch>F(2,64)
    K=64
    joint=solo=mass=F(0)
    for h in range(K+1):
        l=K-h
        prob=math.comb(K,h)*p**h*(1-p)**l
        H=1-((h-1)*same+l*lo)/(K-1) if h else F(0)
        L=1-(h*hi+(l-1)*same)/(K-1) if l else F(0)
        if h and l:
            assert 1>=H>L>=0
        mass+=prob
        joint+=prob*(h*H+l*L)/K*(h-K*p)
        solo+=prob*(h*H*(1-p)-l*L*p)/K
    print('binomial batch and individual',joint,solo)
    assert mass==1 and joint==batch and solo==individual



def case_35():
    a,b,c,d=nums("66.41 64.54 64.01 64.74")
    pair(b-a,d-c,F("-1.87"),F(".73"))
    assert b-a<0<F(".53") and abs(d-c-F(".63"))>F(".015")
    rows=[nums(s) for s in [
        '22.89 64.01 81.76 38.15 66.41 54.64','23.32 64.74 84.37 41.79 64.54 55.55',
        '23.35 66.21 86.85 43.98 69.62 58.01','27.71 62.53 61.92 43.85 65.26 52.25',
        '28.14 61.94 68.59 46.29 65.18 54.03','31.26 65.18 71.04 51.43 66.87 57.16']]
    for i,j,claim in [(4,4,'-.06'),(5,3,'12.28'),(5,4,'.46')]:
        change=rows[i][j]-rows[3][j]
        print('CogVideoX change, printed:',float(change),claim)
        assert abs(change-F(claim))>F('.015')
    c=[100,-50,-66,-64,0,89]
    q=[sum(a*b for a,b in zip(col,c)) for col in zip(*rows)]
    print([float(v) for v in q],float(avg(rows[1][:5])))
    assert q[-1]-max(q[:-1])==F('7.21')>F('.01')*sum(map(abs,c))
    assert all(avg(rows[i][:5])>avg(rows[(i//3)*3][:5]) for i in (1,2,4,5))


def case_143():
    t=nums("41.04 14556 37.5 12148 37.11 12822 39.17 11740")
    d=nums("41.04 14556 37.5 12148 37.11 12822 39.17 11740")
    q=nums("81.04 22613 76.2 21056 74 20702 78.13 20663")
    assert t==d and all(a!=b for a,b in zip(t,q))
    print(100*(504-419)/504)


def case_144():
    a,b,c,d=nums("89.77 92.68 89.91 92.87")
    pair(c-a,d-b,F(".14"),F(".19"))


def case_147():
    for a,b in [(280,192),(360,272),(520,432),(840,752)]:print(round(100*(a-b)/a,2))
    assert 100*(1-752.5/839.5)>10.36>9.555


def case_151():
    print(283648+1050112)
    assert 283648+1050112==1333760<10**7


def case_152():
    print(F("1.65")-F("1.61"))
    assert min(1.65,1.61)==1.61 and max(4.35,4.40)<4.68


def case_156():
    for a,b,d in [(12132,12899,930),(11210,12989,99),(10973,12642,-242)]:
        u,v=a-11464,b-12636
        print(u,v,u+v,(u+v)/2,d)
        if d==930:assert d>max(u,v)+2
        if d==-242:assert abs(d-u-v)>3


def case_157():
    rows=[nums(s) for s in ["81.01 40.90 52.66 58.00","81.65 41.20 55.32 58.20","82.26 40.46 57.92 58.40","82.51 41.24 56.71 59.00","81.90 40.54 57.99 56.80"]]
    m=[avg(x) for x in rows]
    d=[b-a for a,b in zip(rows[0],rows[-1])]
    w=1-F(".02")/(min(d[:3])-d[3])
    print([float(x) for x in m],float(w))
    assert w>F(".976") and max(m)==m[3] and m[3]-m[2]==F(".105")


def case_158():
    assert 5%8==5
    print(5%8,40000*12*4096*5*8)


def case_161():
    def fits(n,v):
        return 2*abs(1000*round(F(n*v,1000))-n*v)<=n
    def candidates(values):
        return [n for n in range(1,371) if all(fits(n,v) for v in values)]
    a=candidates([112,239,328,86,220,328,149,328,493,198,358,556,299,500,675,407,679,858,500,825,951])
    b=[min(candidates(row)) for row in [(750,0,387),(1000,373,0),(821,362,406),(702,125,125)]]
    print(a,b,sum(b))
    assert a==[268] and b==[80,51,207,104]
    def variance(r):return ((r-.005)**2/.145,(r+.005)**2/.135)
    print(variance(6.76),variance(5.02))
    assert variance(6.76)[0]>variance(5.02)[1]


def case_163():
    a,b=nums("49.8 .2")
    pair(a*5,b*5,249,1)
    assert 100*a/(a+b)==F("99.6")


def case_164():
    pair(F(7,2),F(6)/F("2.5"),F("3.5"),F("2.4"))


def case_165():
    import numpy as np
    s=[1,.92,.83,.75,.67,.58,.5,.42,.33]
    data=[(a,1,y) for a,y in zip(s,[81.8,81.31,80.9,80.2,78.1,77.4,72.69,69.44,64.84])]
    data+=[(1,t,y) for t,y in zip(s[1:],[81.07,80.4,78.9,77.8,76.7,75.2,74.5,73.9])]
    data+=[(.92,.92,80.34),(.92,.83,80.03),(.83,.83,78.88),(.83,.75,78.08),(.75,.75,76.52)]
    small=data[:6]+data[9:14]+data[17:]
    small[4]=(.67,1,78.2)
    small[6]=(1,.92,81.26)
    for pts in [data,small]:
        n=len(pts)
        y=np.array([c for a,b,c in pts])
        results=[]
        for deg in range(1,5):
            def basis(a,t):
                return [a**i*t**(j-i) for j in range(deg+1) for i in range(j+1)]
            X=np.array([basis(a,b) for a,b,c in pts])
            pred=np.zeros(n)
            for i,j in combinations(range(n),2):
                keep=np.ones(n,bool)
                keep[[i,j]]=False
                c=np.linalg.lstsq(X[keep],y[keep],rcond=None)[0]
                pred[~keep]+=X[~keep]@c
            e=pred/(n-1)-y
            c=np.linalg.lstsq(X,y,rcond=None)[0]
            best=max(range(5,12),key=lambda a:basis(a/12,(16-a)/12)@c)
            results.append((np.mean(e**2)**.5,deg,np.abs(e).mean(),best,c))
        rmse,deg,mae,best,c=min(results)
        print(n,deg,mae,rmse,best,16-best,c)
        assert deg==2 and best==(10 if n==22 else 8)
        assert (round(float(mae),4),round(float(rmse),4))==((.4454,.6079) if n==22 else (.4066,.4870))
        if n==16:
            assert np.allclose(c,[31.684374,39.298158,50.653461,-11.704586,-8.338992,-19.795489],rtol=0,atol=6e-7)


def case_166():
    for base,claim in [(40.1,14.7),(48.3,6.4)]:
        gap=54.2-base
        print(gap,100*gap/base)
        assert abs(gap-claim)>.15 and abs(100*gap/base-claim)>1


def case_170():
    def var(x):return avg([v*v for v in x])-avg(x)**2
    for g,q,b,a,c in [([F(1,2),-F(1,2)],[1,1],0,F(1,4),0),([1,0,-1],[1,0,1],F(2,3),F(2,27),F(4,27))]:
        x=[v-b for v in q]
        assert avg(g)==0 and avg([u*v for u,v in zip(g,q)])==0
        pair(var([u*v for u,v in zip(g,x)]),avg([u*u for u in g])*var(x),a,c)


def case_171():
    a=set("cheetah-run walker-walk walker-run hopper-hop humanoid-walk humanoid-run finger-spin reacher-easy reacher-hard cartpole-swingup".replace("-","").split())
    b=set("BallInCup CheetahRun CartpoleBalanceSparse FingerSpin CartpoleSwingupSparse CartpoleBalance WalkerRun CartpoleSwingup AcrobotSwingup SwimmerSwimmer6".lower().split())
    print(sorted(a&b),sorted(a-b),sorted(b-a))
    assert len(a)==len(b)==10 and len(a&b)==4


def case_172():
    a=[64,55,27,71,93,90,89,87,43,50]
    b=min(sum(c) for k in range(3,9) for c in combinations(a,k))
    print(b,b-53)
    assert b==120>53


def case_189():
    a=[F(2**(w-1),2**10-1) for w in range(1,11)]
    print(a[0],a[-1],a[-1]/a[0])
    assert sum(a)==1 and a[-1]/a[0]==512
    raw=[F(1,2**i) for i in range(10)]
    normalized=[x/sum(raw) for x in raw]
    assert normalized==a[::-1]
    print('scheduler, newest over oldest',normalized[0]/normalized[-1])


def case_190():
    a,b=[100*(v/51.92-1) for v in (54.27,52.07)]
    print(a,b,80.21-79.98)
    assert a>4.5 and b<.3


def case_197():
    rows=[nums(s) for s in ["11.4 4.9 31.3 43.6 7.4 15.6 19.0","27 6.8 54.9 76 25 34.7 37.4","16.5 15 52.1 82.4 33.1 47.1 41","29.4 23.1 65.6 87.6 37.5 57.2 50.1","33.4 25.7 67.5 88.9 39 55.1 51.9","25.8 16.4 61.2 80.4 39.7 43.7 44.5"]]
    c=[10,2,2,21,-34,2]
    y=[sum(k*x for k,x in zip(c,col)) for col in zip(*rows)]
    print([float(x) for x in y])
    assert min(y[:-1])-y[-1]>F(".1")*sum(map(abs,c))
    meancheck("33.4 25.7 67.5 88.9 39 55.1","51.9")
    meancheck("33.4 22.6 62.9 88.4 40.8 50.4","49.9")


def case_209():
    a,b=nums(".10 .15")
    pair(b-a,b/a,F(".05"),F("1.5"))


def case_222():
    for h,m,l,k,bins in [(896,4864,24,128,12),(1536,8960,28,256,16)]:
        lora=l*16*(4*h+2*(h+k)+3*(h+m))
        base=151936*h+l*(2*h*h+2*h*k+3*h*m+h+2*k+2*h)+h
        total=lora+bins*h+(h+1)*256+257
        print(base,lora,total)
        assert lora==(8798208 if h==896 else 18464768)
        if h==896:assert base==494032768 and 35.7e6/(base+35.7e6)>.06


def case_224():
    for t in (21.8,51.38):print(274.2/t,2074/t)
    assert F("51.38")-F("21.8")==F("29.58")


def case_225():
    a,b,c=nums("26.83 28.05 29.27")
    pair(b-a,c-b,F("1.22"),F("1.22"))


def case_256():
    before,after,gain,e=nums("19.6 21.2 1.8 .05")
    print(after-before,after-before+2*e,gain-e)
    assert after-before==F("1.6") and after-before+2*e<gain-e


def case_258():
    print(576/173,15.29/4.56)
    assert 576/172.95<3.545 and round(15.29/4.56,2)==3.35


def case_260():
    a,b,c=nums("73.85 73.89 79.01")
    pair(c-a,c-b,F("5.16"),F("5.12"))
    assert b-a>F(".01")


def case_262():
    a,b=nums("3.8 3.6 7.7"),nums("3.9 5.5 7.7")
    print(a[0]-a[1],b[0]-b[1])
    assert a[0]>a[1] and b[0]<b[1] and max(a)==max(b)==F("7.7")


def case_274():
    for a,b,c in [(2862.22,2498.13,2148.82),(4626.94,4261.65,3968.20),(8188.41,7848.12,7755.74)]:
        print(a/c,b/c,100*(1-c/a),100*(1-c/b))
        assert c<min(a,b)


def case_301():
    b,a,x=nums("25.68 26.91 26.51")
    pair(a-b,x-b,F("1.23"),F(".83"))
    assert a-x==F(".4") and abs(x-b-F(".97"))>F(".015")


def case_311():
    meancheck("7.83 9.25 9.52 8.25 9.18","8.87")
    meancheck("6.19 8.63 9.46 6.83 7.56","7.56")


def case_312():
    a=nums("61.5 71.5 42.9 59.3 61.4 28.3")
    pair(avg(a+[F("61.5")]),avg(a+[F("26.6")]),F("55.2"),F("351.5")/7)


def case_320():
    def gain(a,b):return 100*(a/b-1)
    print(gain(411,386),gain(411,373),gain(660,616))
    assert gain(4115,3855)<7.135<7.145<gain(4105,3735)
    assert round(gain(660,616),2)==7.14


def case_323():
    a,b,c,d=nums("49.00 56.71 17.21 24.59")
    pair(b-a,d-c,F("7.71"),F("7.38"))
    assert d-c-F("4.94")==F("2.44")


def case_324():
    print(27.32/4.43,3719.5/599.9)
    assert round(27.32/4.43,2)==6.17 and round(3719.5/599.9,2)==6.20


def case_334():
    print(719+3048+2038)
    assert 5807-sum([719,3048,2038])==2


def case_366():
    rows=[nums(x) for x in [
    "18.8219 .8294 .1659 17.0526 .8163 .1760","19.6839 .8381 .1518 18.4702 .8337 .1485",
    "19.7978 .8566 .1764 18.3241 .8437 .1682","19.6373 .8045 .3550 23.5001 .8527 .1529",
    "18.9917 .8244 .1667 17.4592 .8108 .1785","19.4673 .7518 .1503 19.3375 .7217 .4036",
    "13.5084 .7376 .3514 13.7724 .7479 .3034","20.6112 .8561 .1497 19.9953 .8650 .1288"]]
    r=[]
    for j,col in enumerate(zip(*rows)):
        assert len(set(col))==8
        r.append([1+sorted(col,reverse=j%3!=2).index(x) for x in col])
    m=[avg(row) for row in zip(*r)]
    b=[col[3]+5*col[4]+col[6] for col in r]
    print(m,b)
    assert min(b)>3.8+5*5.5+7.3+7*.05 and m[5]<m[4] and min(m)==m[7]


def case_372():
    a,b=F(".4862"),F(".6973")
    e=F(".00005")
    print(a+b*b,float(a+b*b),1-float(b)**2,math.sqrt(1-float(a)))
    assert a+e+(b+e)**2<F(".973")


def case_378():
    a,b,c,d=nums("63.0 61.5 62.8 62.5")
    pair(a-b,c-d,F("1.5"),F(".3"))


def case_411():
    a,b,c,e=nums(".46 .12 .32 .005")
    print(a-b,a-b-2*e,c+e)
    assert a-b-2*e>c+e


def case_414():
    for a,b,c,d in zip(nums("96.5 79.6 58.9"),nums("92.4 52.1 52.2"),nums("94.4 57.7 57.1"),nums("2.1 21.9 1.8")):
        print(a-b,float(100*(a-b)/b),a-c)
        assert a-b!=d==a-c


def case_417():
    print(232450-189418,232450/189418,8.17*189418/232450)
    assert F(232450,189418)>F(8175,8165)


def case_441():
    for k in (10,100,1000):
        lo=F(1,k*k)
        print(lo,2*(k-1),F(2,3)*(1-F(1,k**3)))
        assert -1-F(1,2)<-1<1-F(1,2)


def case_453():
    for row in ["51 51.9 56.8 51.9 52.6 54.2 49 53.6 55.8 56.5 59.1","16.1 15.7 20.4 17.7 18.2 19.6 18 20.6 16.3 20.4 22.2"]:
        x=nums(row)
        print(x[-1]-x[-2],x[-1]-max(x[:-1]),x[-1]-max(x[i] for i in [2,5,9]))
        assert x[-2]<max(x[:-1])<x[-1]


def case_477():
    ols=nums("96.2 5807 83.3 17314 83.3 20880")
    ridge=nums("96.2 6092 86.7 18867 76.7 21100")
    appendix=nums("96.2 6092 86.7 18867 76.7 21100")
    print(ridge[2]-ols[2])
    assert ridge==appendix and sum(a!=b for a,b in zip(ols,appendix))==5


def case_478():
    for x in nums(".1041 .3514"):
        e=F(".00005")
        print(x-e,e)
        assert x-e>e


def case_479():
    pair(3*3*10000,3*3*1000,90000,9000)


def case_480():
    meancheck("92.07 67.56 75.55 50.35 62.75 61.85 52.10 45.86 30.16 96.62 89.18","64.22")
    meancheck("99.02 92.74 97.23 87.14 94.67 95.42 89.58 78.50 71.30 99.15 94.57","90.90")
    other=nums("91.95 65.43 73.25 49.20 59.70 59.25 51.15 42.76 29.08 96.34 88.33")
    print("statistical test column",float(avg(other)))
    assert round(avg(other),2)==F("64.22")


def case_481():
    a,b,c,d=nums("3.8 35.4 3.2 40.6")
    pair(b-a,d-c,F("31.6"),F("37.4"))
    pair(F("65.5")-c,F("65.5")-d,F("62.3"),F("24.9"))


def case_482():
    a=nums(".6963 .6721 .6850 .6991 .6952 .6967 .7091 .7105 .7199 .7420")
    order=sorted(range(10),key=a.__getitem__,reverse=True)
    print(order,100*(a[9]-a[8]))
    assert order[:4]==[9,8,7,6]


def case_483():
    a=nums("74.1 65.3 15.2 19 40.8 22.9 5.5")
    b=nums("80.6 72.6 20.9 27 40.5 27.7 7")
    d=[v-u for u,v in zip(a,b)]
    print([float(x) for x in d])
    assert sum(x>0 for x in d)==6 and d[4]==F("-.3")


def case_488():
    q=nums("39.22 39.36 39.71 62.92 45.76 59.42 63.77 50.44 50.09 52.22 65.14 53.85 56.60 56.00 52.21")
    print(sum(q),float(avg(q)))
    assert round(avg(q),2)==F("52.45") and F("52.54")-avg(q)>F(".01")


def case_490():
    samples=[(2,0),(0,1)]
    mom=[[avg([g[i]*g[j] for g in samples]) for j in range(2)] for i in range(2)]
    assert mom==[[2,0],[0,F(1,2)]]
    e=[avg(c)**2 for c in zip(*samples)]
    pair(sum(e),max(e),F(5,4),1)


def case_1063():
    c=3
    p=[F(1,2)]*2
    pair(sum(c+x for x in p),sum(c+1 for x in p),7,8)


def case_u53():
    def min_votes(parts):
        for d in range(1,181):
            k=[round(F(d*p,1000)) for p in parts]
            if sum(k)==d and all(2*abs(d*p-1000*v)<=d for p,v in zip(parts,k)):
                print(parts,d,k)
                return d
    a=min_votes([66,198,736])
    b=min_votes([66,22,912])
    assert a==b==91 and a+b>12*15


def case_liu26eh():
    N,l,u,x=2,F(0),F(1),F(1)
    s=F(2**N-1)/(u-l)
    xr=round(s*(min(max(x,l),u)-l))
    paper=s*xr+l
    step=(u-l)/(2**N-1)
    source=round((x-l)/step)*step+l
    print("printed, source, inverse",paper,source,xr/s+l)
    assert paper==9>u and source==xr/s+l==u
    I=((1,0),(0,1))
    W=((1,0),(0,0))
    def mm(A,B):
        return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
    assert mm(I,W)==W and mm(I,I)!=W


def case_lu26aj():
    L,m,N=3,10,2
    labels=(1,1)
    assert L>=3 and 4*(m//2)**2>=N and all(-1<=y<=1 for y in labels)
    required=2*labels[0]
    print('width condition',4*(m//2)**2,'second label forced by homogeneity',required,'given',labels[1])
    assert required!=labels[1]


def case_lv26k():
    rows=[
        ('10+10 CROWD', '84.1 84.5 73.9 60.0 65.1 80.1 89.3 82.7 53.3 77.4 63.4 78.5 80.9 83.4 83.9 46.5 72.6 60.9 77.9 71.5 73.5', False),
        ('10+10 IPOW', '79.8 83.7 78.0 63.1 65.1 81.3 87.0 84.8 62.0 71.3 64.9 82.5 79.0 79.1 83.8 48.6 66.0 67.8 74.9 74.2 73.8', False),
        ('15+5 OW-DETR', '77.1 76.5 69.2 51.3 61.3 79.8 84.2 81.0 49.7 79.6 58.1 79.0 83.1 67.8 85.4 33.2 65.1 62.0 73.9 65.0 69.4', True),
        ('15+5 CAT', '75.3 81.0 84.4 64.5 56.6 74.4 84.1 86.6 53.0 70.1 72.4 83.4 85.5 81.6 81.0 32.0 58.6 60.7 81.6 63.5 72.2', True),
        ('15+5 OrthogonalDet', '81.8 79.3 71.0 71.0 58.8 62.1 82.6 89.7 79.8 47.0 80.5 61.1 79.9 80.2 81.6 44.2 65.5 71.5 75.6 74.2 72.6', True),
        ('15+5 CROWD', '82.8 80.6 72.5 59.6 61.3 83.1 89.3 83 49.2 86.1 62.2 83.7 86 80.3 82.8 46.1 80 63.7 79.5 75.6 74.4', False),
        ('15+5 IPOW', '77.9 79.5 77.0 65.7 63.0 82.2 86.2 87.7 56.6 82.8 68.9 86.7 85.9 79.6 84.8 44.6 71.7 68.6 74.6 75.2 75.0', False),
        ('19+1 OW-DETR', '70.5 77.2 73.8 54.0 55.6 79.0 80.8 80.6 43.2 80.4 53.5 77.5 89.5 82.0 74.7 43.3 71.9 66.6 79.4 62.0 70.2', True),
        ('19+1 CAT', '86.0 85.8 78.8 65.3 61.3 71.4 84.8 84.8 52.9 78.4 71.6 82.7 83.8 81.2 80.7 43.7 75.9 58.5 85.2 61.1 73.8', True),
        ('19+1 CROWD', '81.7 80.3 77.4 57.2 66.8 80.7 87.1 67.9 49.4 87.3 65.6 84.2 85.4 79.9 81.6 48.6 77.0 69.0 82.2 75.3 74.2', False),
        ('19+1 IPOW', '81.1 78.7 78.2 56.3 63.5 77.2 86.2 86.8 59.5 79.8 64.7 86.3 83.0 78.8 83.2 49.3 74.4 71.6 81.0 71.0 74.5', False),
    ] 
    for name,data,mismatch in rows:
        values=nums(data)
        assert len(values)==21
        mean=avg(values[:20])
        gap=abs(mean-values[-1])
        print(name, float(mean),float(values[-1]),float(gap))
        assert (gap>F(1,10))==mismatch
    assert sum(r[-1] for r in rows)==5


def case_qiu26j():
    for e in [F(1,10),F(1,100),F(1,10000)]:
        v=[e*x/50 for x in (10,10,30)]
        assert max(map(abs,v))<=e
        lin=[sum(v[:2]),v[2]]
        mass=[sum(math.exp(t) for t in v[:2]),math.exp(v[2])]
        print(float(e), list(map(float,lin)),mass)
        assert lin[0]<lin[1] and mass[0]>mass[1]


def case_wang26jn():
    total=8*141
    assert total==1128 and 1600-total==472 and 1600/8==200
    assert total*2**30/10**9 < 1212
    print('GB',total,'gap',1600-total,'even if GiB',total*2**30/10**9)


def case_wu26g():
    h=F(1,2)
    r=F(1,200)
    for x,t,p in [(592,F('58.23'),F('58.08')),(419,F('70.49'),F('70.34'))]:
        lo=100*(1-(x+h)/(1419-h))
        hi=100*(1-(x-h)/(1419+h))
        print(x,float(lo),float(hi),'gap (pp)',float(t-p))
        assert t-p==F('0.15') and p+r<lo and t+r>=lo and t-r<=hi
        original=F('1418.6')
        example=((F('592.48') if x==592 else F('418.64')))
        assert abs(example-x)<h and abs(100*(1-example/original)-t)<r
    for x,t in [(16274,F('59.43')),(11264,F('71.92'))]:
        assert abs(100*(1-F(x,40110))-t)<r


def case_zhang26hm():
    weights=(1,2)
    logs=(-10,-7)
    avglog=F(sum(w*x for w,x in zip(weights,logs)),sum(weights))
    real=[4+(x-avglog)/2 for x in logs]
    assert real==[3,F(9,2)]
    bits=[math.floor(x) for x in real]
    budget=sum(weights)*4
    cost=lambda v:sum(w*b for w,b in zip(weights,v))
    priority=[F(2)**x*F(4)**(-b) for x,b in zip(logs,bits)]
    assert priority[1]==2*priority[0] and cost(bits)==11<budget
    bits[1]+=1
    print('budget, integer cost per N, mean',budget,cost(bits),F(cost(bits),sum(weights)))
    assert cost(bits)==13>budget==cost([4,4])


def case_369():
    assert avg(nums("82.9 94.0 93.1"))==90
    print(F("91.5")-90,F("91.5")-F("90.1"))


def case_u12():
    lo,hi=0,1
    turns=F(hi-lo,hi-lo)
    print('Maximum in turns:',turns,'Interior overlap:',(max(116,255),min(355,394)))
    assert turns==1 and 116<300<355 and 255<300<394


def case_u111():
    doc=fitz.open(ROOT/'papers/u111.pdf')
    bars=sorted((d['rect'].x0,d['rect'].height) for d in doc[7].get_drawings() if d['fill'] and 120<d['rect'].x0<136 and 316<d['rect'].y0<329 and 5<d['rect'].width<6)
    doc.close()
    assert len(bars)==2
    reduction=100*(1-bars[1][1]/bars[0][1])
    print('RULER 99% bars (x, height), reduction %:',bars,reduction)
    assert round(reduction,1)==18.3


def case_xing26b():
    printed="Un-"[:-1]+"viersity"
    assert printed=="Unviersity"
    corrected=printed[:2]+printed[3]+printed[2]+printed[4:]
    assert corrected=="University"
    print(printed,corrected)


def case_370():
    from itertools import product
    grid=list(product((-1,0,1),repeat=2))
    alt=[(-1,-1),(-1,1),(1,-1)]+[(1-F(j,50),1) for j in range(6)]
    def D(points):
        assert len(set(points))==9
        return avg([min((a-x)**2+(b-y)**2 for x,y in points if (a,b)!=(x,y)) for a,b in points])
    pair(D(grid),D(alt),1,F(9677,7500))
    a,d,s=F(1,2),F(1,100),8
    h=d/2
    r,b=a-h,a+h
    assert a-d*r>r and a+d*r<b
    loss=b/2
    gain=8*(1-5*b*b/(2*s*s))*F(1,2)*(2*r)**3*(2*r**3/3)
    print("loss upper, gain lower, net lower in B",loss,gain,gain-loss)
    assert gain>loss


def case_371():
    def cdf(x):return math.erfc(-x/math.sqrt(2))/2
    p=(1-cdf(1.25))*(cdf(-.5)-cdf(-1))
    print(p)
    assert .015<p<.016
    for u,v in [(1.26,-.99),(2,-.6),(1.5,-.75)]:
        t=-v/2
        f=lambda x:abs(u+x*v)+x*x
        assert f(t)>1 and t>.25 and all(f(x/1000)>=f(t)-1e-12 for x in range(1001))
