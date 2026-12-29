from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A004.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='46ad9bde0a890c67fa6419c0233901da71743d92fb47d00b0e2cd5357c3eae81'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'i=j exp' in p(5) and 'τ i j = 1 r(yj)−r(yi)' in p(5) and 'mini>j' in p(5)
r=[3,2,1]
for j in range(len(r)-1):
 assert r[j]-r[j]==0
 print('j=',j+1,'diagonal denominator',r[j]-r[j])
