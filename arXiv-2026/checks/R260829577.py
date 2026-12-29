# https://arxiv.org/pdf/2608.29577v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260829577.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4d85ee8db7e96b4ffdf2e7d2c84de1bc70f1bd0bd8dd0cfecdc072ce49377dbe'
with fitz.open(pdf) as doc:
    assert len(doc)==32
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 13]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260829577 PDF verified')
import re
t=p(13).split('Table 5:')[1]
rows=[]
for tag in ['D1: Event','D2: Event + Nature','D3: Full']:
 s=t.split(tag)[1].split('D2:')[0].split('D3:')[0]
 rows.append(list(map(F,re.findall(r'(?<![↑↓\d])\d+\.\d\d',s)[:8])))
for k in [0,1]:
 for i,r in enumerate(rows):
  avg=sum(r[k:6:2])/3
  print(i+1,k,float(avg),float(r[6+k]))
  assert (abs(avg-r[6+k])>F('0.01'))==(i==1)
a,b,c=[(r[0]-r[4],r[2]-r[4],r[6]-r[4])for r in rows]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
u,v=det(b,c)/det(a,c),det(a,b)/det(a,c)
tol=(1+abs(u)+abs(v))/100
assert tol<F('0.028') and abs(b[2]-u*a[2]-v*c[2])>tol
print(float(u),float(v),float(rows[1][4]+u*a[2]+v*c[2]),float(tol))
