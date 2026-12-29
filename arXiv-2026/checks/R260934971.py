# https://arxiv.org/pdf/2609.34971v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260934971.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0ca990c3b1d62c75872710504a9e6f20404078a43e425cad0113a97d94267a2f'
with fitz.open(pdf) as doc:
    assert len(doc)==30
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 7, 24]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260934971 PDF verified')
assert 'strip descriptions reorder arguments Per-tool representation' in p(4)
assert 'own representation stay within 0.10 of native' in p(7)
assert 'Strip descriptions is the exception on BFCL' in p(24)
table=p(24).split('Per-tool representation')[1].split('Cross-call dependency')[0]
def row(line,label):
    return [F(x.replace('−','-'))for x in line.split(label,1)[1].split()[:10]]
native=row(p(24),'Native ')
strip=row(table,'Strip descriptions ')
ns=row(table,'Namespaced names ')
assert native[2]==F('0.73') and strip[2:4]==[F('-0.23'),F('-0.11')]
assert ns[7]==strip[2]
assert all(abs(v)-F('.005')>F('.10')for v in (strip[2],strip[3],ns[7]))
print('BFCL, implied score after stripping:',float(native[2]+strip[2]),'changes',strip[2],strip[3],ns[7])

# Prior findings in the same manuscript
from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Zhili Tan3' in page(1) and '3Huawei' in page(1)
 assert 'earlier six-variant' in page(27)
 p=page(28)
 assert 'no rejections (invalid calls are executed' in p
 data=p.split('RL, KL= 0.01',1)[1]
 for label,score in [('transaction only','0.49'),('transaction only, bare refusals','0.49'),('transaction only, no rejections','0.08')]:
  row=data.split(label+' 1 ',1)[1].split()[:6]
  print(label,row)
  assert row[-1]==score
 assert 'only 0.09 when invalid calls are executed' in p
 print('Drops in percentage points',[(D('0.49')-D(x))*100 for x in ['0.08','0.09']])
