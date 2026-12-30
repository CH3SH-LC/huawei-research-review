# https://arxiv.org/pdf/2604.07922v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260407922.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f34b6555de9eff33fdd814bbc85ee47544f8b426a60975d273261273ee8c5861'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 14]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260407922 PDF verified')
import re
for j in [6,14]:
 assert '66.7 11305' in p(j) and '68.9 (-1.1) 8202' in p(j)
assert F('68.9')-F('66.7')==F('2.2')
z=[]
for g in p(6).split('Table 1:')[0].split(' COT ')[1:]:
 a=g.split()[:10];c=re.sub(r'\([^)]*\)','',g.split(' SAT ')[1]).split()[:10]
 for j in range(0,10,2):z.append((float(c[j])-float(a[j]),1-int(c[j+1])/int(a[j+1]),int(c[j+1]),int(a[j+1])))
assert len(z)==45
v=[sum(x)/len(z) for x in zip(*z)]
print('change pp, mean percent saving, pooled percent saving',v[0],100*v[1],100*(1-v[2]/v[3]))
assert round(v[0],1)==1.5 and round(100*v[1],2)==27.62 and round(100*(1-v[2]/v[3]),2)==21.96
