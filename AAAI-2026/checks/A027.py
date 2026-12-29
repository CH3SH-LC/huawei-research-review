from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A027.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='014f5f59e96d9a7db0b04a25301b82ef0568856ef20a1825ec6a4c72c5976b40'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'PUMA adapter is trained for 4 epochs' in p(4) and 'Full Retraining 3.00 8 24.0 1x PUMA (2k users) 0.16 3 0.48 50x' in p(5)
assert 'consistently matches or exceeds' in p(5)
assert 'Random (6k) 0.9320 0.6098 0.6585 0.6636 1.1128 0.8578' in p(6)
assert '(PUMA) 0.9315 0.5986 0.6346 0.6344 1.1111 0.8616' in p(6)
d=[round(a-b,4) for a,b in zip([.9315,.5986,.6346,.6344,1.1111,.8616],[.932,.6098,.6585,.6636,1.1128,.8578])]
assert d==[-.0005,-.0112,-.0239,-.0292,-.0017,.0038]
print([24/(.16*n) for n in [3,4]],d)
