# Public author manuscript https://arxiv.org/pdf/2609.37041v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260937041.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e4c19eb7347fc7489261ad35a47a60361f3e444408d91ec04923848de1b11906'

with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Huawei' in page(1)

 from fractions import Fraction
 rows=re.findall(r'Contrastive beam search \((low|high) α\).*?1/α = (0\.\d+)',page(17))
 assert rows==[('low','0.25'),('high','0.7')] and '1/α ∈ {0.25, 0.7}' in page(16)
 lo,hi=[1/Fraction(r) for _,r in rows]
 assert lo>hi and 'lower α setting' in page(7)
 print('low alpha',lo,'high alpha',hi)
 scores=[list(map(float,x)) for x in re.findall(r'(0\.\d{3}) (0\.\d{3}) (0\.\d{3})',page(6))]
 assert len(scores)==28
 wins=sum(max(col[-2:])>=max(col[:-2]) for i in range(0,28,7) for col in zip(*scores[i:i+7]))
 print('Table 1 wins or ties',wins)
 assert wins==11
