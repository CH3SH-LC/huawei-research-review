from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'EX2349.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f490c21bfc3616818aca873d121691cfec072040710424fb772dc682a4579522'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
from decimal import Decimal as D
assert 'Markus Steinberger1,2' in p(1) and '2 Huawei Technologies, Austria' in p(1)
s=p(11)
assert s.count('all scenes')>=2 and 'ef18cf0708' in s
assert 'RaDe-GS 0.642 0.628 0.618 0.600 0.557' in s
for page in (10,11):
 rows=[list(map(D,a.split())) for a in re.findall(r'(?:0\.\d{3} ){6}0\.\d{3}',p(page))]
 assert len(rows)==8 and all(abs(sum(r[:6])/6-r[6])<D('0.001') for r in rows)
cols=list(zip(*rows))
v=cols[4]
assert v[4]==max(v) and v[4]-max(v[-2:])>D('0.001')
for choose in (lambda a:a[-2],lambda a:max(a[-2:])):
 missed=[i+1 for i,a in enumerate(cols[:6]) if choose(a)<max(a[:-2])]
 assert missed==[5]
print('Scene ef18cf0708, baseline leads:',v[4]-v[-2],v[4]-v[-1])
print('Full-method average:',sum(rows[-2][:6])/6,'reported:',rows[-2][6])
assert max(cols[-1])==rows[-2][6]
