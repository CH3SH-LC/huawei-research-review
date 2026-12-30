# https://arxiv.org/pdf/2603.16195v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260316195.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9c12534fac24ed78b28616e1159175f400f91290a6a9c26443970d50dff3e63a'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260316195 PDF verified')
import re
s=p(11).split('Table 2:')[1]
assert '(28 tasks) (11 tasks) (11 tasks) (50 tasks)' in s
rows=[list(map(F,t.split()))for t in re.findall(r'0\.\d{3} 0\.\d{3} 0\.\d{3} 0\.\d{3}',s)]
assert len(rows)==8
for j,(a,b,c,h) in enumerate(rows):
 v=(28*a+11*b+11*c)/50
 print(j+1,float(v),float(h))
 assert (abs(v-h)>F('.001'))==(j<5)
