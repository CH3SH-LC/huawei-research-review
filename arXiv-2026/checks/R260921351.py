# https://arxiv.org/pdf/2609.21351v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260921351.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f78a23b5747186142c24c442675bf6f1d14010b66ed6d85bb2fe0697b9c488b8'
with fitz.open(pdf) as doc:
    assert len(doc)==10
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 5]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260921351 PDF verified')
assert 'rule violations are conditionally independent' in p(4) and 'exact Bayes denominator' in p(5)
assert 's1 is discarded if' in p(5) and 'randomly chosen from the set {s2, s3}' in p(5)
def edit(a,b):
 row=list(range(len(b)+1))
 for i,u in enumerate(a,1):
  old,row=row,[i]
  for j,v in enumerate(b,1):row.append(min(old[j]+1,row[-1]+1,old[j-1]+(u!=v)))
 return F(row[-1],max(len(a),len(b)))
S=['AA','BA','AB']
z=[sum(edit(s,t)for t in S) for s in S]
assert z[0]<min(z[1:]) and z==[1,F(3,2),F(3,2)]
a,b=F(1,10),F(9,10)
joint=(a*a+b*b)/2
prod=((a+b)/2)**2
assert joint==F(41,100)>prod==F(1,4)
print(z,joint,prod)
