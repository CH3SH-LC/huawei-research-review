# https://arxiv.org/pdf/2610.37186v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261037186.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e0870f3a7a68b628a34eeb7aa0f9d39ca1b80370f10b53dabcd8ea2b5b57c947'
with fitz.open(pdf) as doc:
    assert len(doc)==20
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 9, 10, 11, 13, 14, 15, 17, 18]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261037186 PDF verified')
import re
assert 'Huawei Foundation Model Department' in p(1)
assert '1, 000 identically distributed images' in p(9) and '1, 000 non-overlapping' in p(18)
def rows(n):
    return [[int(v.replace('.','')) for v in re.findall(r'(\d+\.\d+)%',s.split('Lev.Acc.')[0])]for s in p(n).split('Deg.Acc. ')[1:3]]
q,v=rows(10)
g,v2=rows(15)
assert v==v2 and [x[-1] for x in [v,q,g]]==[8218,6657,5996]
for r in (v,q,g):
    assert r[-1]%10 and abs(sum(r[:5])/5-r[5])>1
    print('equal category mean and printed percentage',sum(r[:5])/500,r[5]/100)
def fits(n,t):
    return abs(round(F(n*t,10000))*10000-n*t)*2<=n
N=[]
for j in range(5):
    den=[n for n in range(1,1001) if all(fits(n,r[j]) for r in (v,q,g))]
    assert den[0]+1 not in den
    N.append(den[0])
assert N==[223,202,223,217,134] and sum(N)==999
for r,t in zip((v,q,g),(821,665,599)):
    assert sum(round(F(x*n,10000))for x,n in zip(r,N))==t and fits(sum(N),r[-1])
    print('consistent count',t,'/',sum(N))
values=[(int(x),int(y))for x,y in re.findall(r'0\.(\d{3})/0\.(\d{3})',p(11).split('NIQE [13]')[1])]
assert len(values)==96
T=[values[i:i+8]for i in range(0,len(values),8)]
for i,k in [(8,0),(10,1)]:
    avg=sum(x[k]for x in T[i][:7])/7000
    print('Table 4',avg,T[i][7][k]/1000)
    assert abs(avg-T[i][7][k]/1000)>.001
c=[1,-5,-2,3,-4,5]
D=[sum(k*(r[j][0]-r[7][0])for k,r in zip(c,T[3:9]))for j in range(7)]
assert min(D)==141>sum(map(abs,c))
print('weighted PLCC residuals',D)


assert all(z in p(17) for z in ['798 high-resolution','698 images','remaining 120 HR images','Stage 2 (MLLM-driven candidate generation)'])
assert 698+120-798==20 and 'Stage 1: Candidate Generation' in p(8)
for n,s in [(13,'Nima: Neural image assessment'),(14,'Teaching large language models to regress'),(14,'Descriptive image quality assessment in the wild')]:assert p(n).count(s)==2
print('C.1 excess',698+120-798)

