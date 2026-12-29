# https://arxiv.org/pdf/2604.10436v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260410436.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='29f949564d1d6ed141cbfa7c95f780d75694778ba435244fc07b1422807b3a31'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7, 8, 12]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260410436 PDF verified')
import re
assert '195 complex signs' in p(6) and 'strict human judgment' in p(6)
assert '195 distinct traffic sign' in p(12)
assert '34 Direction signs, 21 Notice signs, 50 Lane signs, and 14 Construction signs' in p(12)
assert 195-sum([34,21,50,14])==76
def counts(v,n):return [k for k in range(n+1) if abs(100*F(k,n)-F(v))<=F(1,200)]
rows=re.findall(r'(?:InternVL3|Qwen2.5-VL|Pangu-MM)-\d+B((?: \d+\.\d\d){10})',p(7).split('Caption SFT Performance')[0])
assert len(rows)==5
for row in rows:
    r=row.split()
    assert not counts(r[4],195)
    hits=[counts(x,n)[0] for x,n in zip(r,[34,21,103,14])]
    print(r[4],hits,sum(hits))
    assert counts(r[4],172)==[sum(hits)]
assert 'invariably lower' in p(7) and rows[0].split()[4::5]==['54.07','55.38']
for x in ['80.27 79.48','83.59 83.08']:assert x in p(7)
for x in ['74.87 78.26','77.95 81.03','3.32% and 3.60%','Pangu (3.12%) and Qwen (2.77%)']:assert x in p(8)
assert [8359-8027,8308-7948,7795-7487,8103-7826]==[332,360,308,277]
