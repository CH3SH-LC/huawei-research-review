from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A041.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e0b3cc0f4f349aa86e09b6d6b95fe8bc8a19a107d2ae15c143ff0a0e0d50ec77'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
b=[67.21,61.93,62.35,17.97]
assert '67.21 61.93 62.35 17.97' in p(5) and 'Mst,k' in p(5)
def score(x,h=0):return 25*sum(s*((v+s*h)/(u-s*h)-1) for v,u,s in zip(x,b,[1,1,1,-1]))
for n,s,t,ok in [(5,'74.14 61.75 65.69 14.48',8.70,True),(6,'74.10 60.92 65.05 14.66',8.70,False),(6,'69.66 62.02 65.00 17.00',3.22,False),(6,'72.47 62.00 65.99 16.48',5.56,False)]:
 assert s+f' +{t:.2f}' in p(n)
 x=list(map(float,s.split()))
 lo,hi=score(x,-.005),score(x,.005)
 assert (lo-.005<=t<=hi+.005)==ok
 print(t,lo,score(x),hi)
assert 'G2T-only 73.63 60.92 63.96 15.11 +6.59' in p(6) and 'T2G-only 71.97 59.58 64.55 14.42 +6.64' in p(6)
assert 'followed by G2T, while T2G performs worst' in p(7)
