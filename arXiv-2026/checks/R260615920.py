# Public author manuscript https://arxiv.org/pdf/2606.15920v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260615920.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='60af04d3116bba7ca8f5ea69820a0f522dfc7aa840a1038dd437ef9b7411acee'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Qi Tian2,8' in page(1) and '8 Huawei' in page(1)
 assert 'unweighted mean over its nine datasets' in page(5)
 assert 'external baseline scores taken from the corresponding publications' in page(24)
 s=page(6)
 assert 'reported 81.05' in s
 for label,total,printed in [('OPPO','728.50','81.05'),('OmniOPSD (Ours)','757.21','84.13')]:
  row=list(map(D,s.split('OPPO ',1)[1].split()[:10] if label=='OPPO' else s.split('OPPO ',1)[1].split(label,1)[1].split()[:10]))
  avg=sum(row[:9])/9
  assert sum(row[:9])==D(total) and row[9]==D(printed)
  print(label,row,'mean',avg,'printed',row[9])
  if label=='OPPO':assert avg+D('.005')<row[9]-D('.005')
  else:assert abs(avg-row[9])<D('.005')
 print('Component gap',(D('757.21')-D('728.50'))/9,'Mean column gap',D('84.13')-D('81.05'))
