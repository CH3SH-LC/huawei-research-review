# Public author manuscript https://arxiv.org/pdf/2610.20538v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261020538.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='76488b6621069400084a62b65a6bec5cf970b0179cebe035d5017fd8b3ea08c8'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Haochen Tan4' in page(1) and '4Huawei Foundation Model Department' in page(1)
 assert 'the complete metric sets are here' in page(25)
 def value(n,label,index):
  return D(page(n).split(label+' ',1)[1].split()[index].strip('%'))
 for name,idx,n,idx2,gap in [('Qwen3.5-35B-A3B',2,26,1,'0.20'),('JanusCoderV-8B',5,27,1,'5.11'),('VinciCoder-8B',4,31,0,'0.14')]:
  a,b=value(10,name,idx),value(n,name,idx2)
  print(name,'Table 3',a,'p.',n,b)
  assert abs(a-b)==D(gap)
 for model in ['VinciCoder-7B','VinciCoder-8B']:
  x=value(10,model,5)
  assert D('62.17')<x<D('67.28')
 s=page(27)
 assert 'PrismaCoder-9B is the strongest open model on HTML' in s
 rows=s.split('Table 12:',1)[1].split('Proprietary')[0]
 assert 'Open models' in rows
 for model,html in [('PrismaCoder-9B','19.44%'),('PrismaCoder-35B','11.11%')]:
  assert rows.split(model+' ',1)[1].split()[8]==html
  print(model,'HTML errors',html)
