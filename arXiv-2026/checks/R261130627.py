# Public author manuscript https://arxiv.org/pdf/2611.30627v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261130627.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1005d5e2aa1101520b289c6d688ae91f702ddde3bf004f3fa79e156c56545c3a'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Leyan Deng2' in page(1) and '2Noah’s Ark Lab, Huawei Technologies' in page(1)
 s=page(19)
 assert '4.14 and 6.56 percentage points' in s and '0.25 and 0.98 percentage points' in s
 rows=[tuple(map(D,r)) for r in re.findall(r'\d+\.\d{3}M (\d+\.\d+)% (\d+\.\d+)%',s)]
 full,partial,mlp=rows
 def diff(a,b):return tuple(x-y for x,y in zip(a,b))
 claimed=(D('4.14'),D('6.56'))
 assert diff(full,mlp)!=claimed and diff(partial,mlp)!=claimed
 assert diff(full,partial)==(D('.25'),D('.98'))
 print('Without GAT vs MLP',diff(partial,mlp),'Full vs MLP',diff(full,mlp),'GAT',diff(full,partial))
