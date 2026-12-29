# Public author manuscript https://arxiv.org/pdf/2603.20799v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260320799.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9860ac627c1cddaee34064a9b4828c9ec136b7fbe617982b70dc306df8d59642'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Jing-Cheng Pang' in p(1)
assert 'Tpost + Apre configuration achieves a +19.29%' in p(4)
assert all(s in p(5) for s in ('Base 0.1628','Tpost + Apre 0.1740 +6.88%','Tpre + Apost 0.1942 +19.29%'))
x,y=[100*(n/1628-1) for n in (1740,1942)]
assert [round(x,2),round(y,2)]==[6.88,19.29]
print(x,y,y/x)
