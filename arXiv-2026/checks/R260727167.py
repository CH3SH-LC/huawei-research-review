# https://arxiv.org/pdf/2607.27167v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260727167.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='31f709984da683dda334ecb0a6757264bb8bafbf3618b85c7ca172925505847d'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 7, 8]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260727167 PDF verified')
assert 'all 200 ProgramBench instances' in p(1) and '200 command-line' in p(5)
assert 'spec agent covers more behaviors than the baseline in 63.5%–77.2%' in p(7)
assert 'union coverage exceeds Direct-Synthesis' in p(8)
v=['77.2','71.2','66.2','63.5']
assert all(x+'%' in p(8) for x in v)
rates=list(map(F,v))
def ok(n,x):
 k=round(x*n/100)
 return abs(F(100*k,n)-x)<=F('0.05')
assert [ok(200,x) for x in rates]==[False,False,False,True]
assert not any(all(ok(n,x)for x in rates)for n in range(1,201))
print('Implied wins out of 200:',[float(x*2)for x in rates])
