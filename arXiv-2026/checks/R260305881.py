# https://arxiv.org/pdf/2603.05881v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260305881.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f1398c5ce05bcad8ca5e63f807cae081eefaf8ca1fe9885386f91bf98c446325'
with fitz.open(pdf) as doc:
    assert len(doc)==17
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 14]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260305881 PDF verified')
assert 'benchmark-category averages' in p(7) and '42.86 34.58 23.92' in p(7)
assert 'Table 7: Per-dataset results for Qwen2.5-3B-Instruct' in p(14)
s='88.55 73.20 3.33 6.67 49.03 20.12 3.40 44.44'
assert 'RLVR Acc '+s in p(14)
v=list(map(F,s.split()))
for r,y,k in [(v[:4],'42.86',True),(v[4:6],'34.58',False),(v[6:],'23.92',False)]:
 avg=sum(r)/len(r)
 print(float(avg),y)
 assert (abs(avg-F(y))>F('.01'))==k
