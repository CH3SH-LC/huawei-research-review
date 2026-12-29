from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A043.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7dff0c32b627a8e61b65953677e95f8c2ffa513625e2543acd67a24f63e05d50'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'Pose-Object Graph increases the success rate by up to 18.33%' in p(5)
a=[[55,65,50,56.67,50,55,50,51.67],[70,80,75,75.00,55,60,55,56.67],[70,80,55,68.33,55,60,60,58.33],[75,80,75,76.67,65,70,75,70.00]]
for row in a:
 assert ' '.join(f'{v:.2f}' if j in [3,7] else str(v) for j,v in enumerate(row)) in p(5)
 for j in [3,7]:assert round(sum(row[j-3:j])/3,2)==row[j]
for u,v in [(3,1),(2,0)]:
 d=[round(a[u][j]-a[v][j],2) for j in [3,7]]
 assert max(d)<18.33
 print(d)
assert round(a[3][7]-a[0][7],2)==18.33
