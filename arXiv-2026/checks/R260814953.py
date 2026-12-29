# https://arxiv.org/pdf/2608.14953v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260814953.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6e00064e50ab719d5b5189ef44d67f2523b97d001a4dec0afaaf84d625836dce'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 8, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260814953 PDF verified')
import re
assert '30 PolyBench/C' in p(7) and 'gain in accuracy of 0.33%' in p(7)
assert '11.83% vs 9.37%' in p(7) and 'all reported metrics' in p(8)
t=p(9)
for s in ['without CoT - 83.33% 83.33%', 'with CoT - 80.00% 80.00%', '90.00% 100.00% 1.175 1.195','90% 100% 1.178 1.198','6.67% 100% 0.99','10% 100% 0.97']:assert s in t
assert round(F(2500,30),2)==F('83.33') and F(2400,30)==80
print('Accuracy delta in points and relative %',3.33,float(100*(F('83.33')/80-1)))
for group,n,v,reported in [('One',5,'1.1016','11.83'),('Two',10,'1.0944','9.37')]:
 vals=re.findall(group+r'-shot Prompt \d+ [^%]+% [\d.]+% ([\d.]+)',t)
 assert len(vals)==n
 mean=sum(map(F,vals))/n
 assert mean==F(v) and abs(100*(mean-1)-F(reported))>F('.05')
 print(group,n,float(mean))
