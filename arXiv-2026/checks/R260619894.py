# Public author manuscript https://arxiv.org/pdf/2606.19894v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260619894.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='520e71be7c1255a5948909085d65090aa2f12e8a7b7569162c98f5a1118d4d58'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'two quadrature points in each of the 46 leaf intervals' in p(38)
assert 'one point at the centre of each of the 26 × 26 leaf squares' in p(38)
assert '16,384 atoms' in p(38)
# Superscripts flattened in extraction. See the typeset exponents on p.38.
assert 2*4**6==8192 and 2**6*2**6==4096
assert 'factor 1.2–3' in p(39) and 'Table 5 repeats three widths' in p(40)
rows=re.findall(r'([xy]) (32|64) (0\.\d+) (\d+) (\d+\.\d+) (\d+\.\d+)',p(40)+' '+p(41))
assert len(rows)==53 and all(float(b)>float(a) for _,_,_,_,a,b in rows)
for d in 'xy':assert sorted(int(w) for g,n,t,w,a,b in rows if n=='64' and d==g)==[32,64]
assert ('y','32','0.00015625','20','0.9738','1.0807') in rows
assert ('x','32','0.000625','192','0.0106','0.0364') in rows
assert 1.08075/.97375<1.2 and .03635/.01065>3
print('8192, 4096 | widths 32,64 | EMA/raw',1.0807/.9738,.0364/.0106)
