# https://arxiv.org/pdf/2611.01936v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261101936.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7e70a86c6ef01168d43c7d2a965094f45103d5d87aa648a98f62f98894b0a860'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7, 8, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261101936 PDF verified')
import re
assert 'Yucheng Zhang' in p(1) and 'Huawei Co., Ltd' in p(1)
assert '820 square matrices' in p(7) and 'on the same 820' in p(8) and 'square-matrix subset' in p(9)
s=p(9).split('< 1× (%)')[1].split('Geo. Mean')[0]
cells=list(map(F,re.findall(r'(\d+\.\d)%',s)))
assert len(cells)==56
bad=[]
for j in range(14):
    values=cells[j::14]
    counts=[[n for n in range(821) if abs(1000*n-int(10*x)*820)<=410]for x in values]
    assert all(len(c)<=1 for c in counts)
    ok=all(counts) and sum(c[0]for c in counts)==820
    if not ok:bad.append(j+1)
    print(j+1,[float(x)for x in values],counts,'compatible',ok)
    if j==6:assert counts==[[113],[118],[77],[511]]
    if j==8:assert counts==[[123],[105],[77],[516]]
assert bad==[3,4,5,7,8,9,14]

assert '(a) Mutiple Buffer (b) Multiple Buffer' in p(6)
