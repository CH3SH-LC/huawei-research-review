# Public author manuscript https://arxiv.org/pdf/2609.34971v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260934971.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0ca990c3b1d62c75872710504a9e6f20404078a43e425cad0113a97d94267a2f'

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
