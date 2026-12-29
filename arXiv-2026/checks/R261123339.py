# Public author manuscript https://arxiv.org/pdf/2611.23339v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261123339.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='738ce6ddfbc740c8647292e53e7cb19a7514dad68d9c10ba824bb8a037d8ba55'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from decimal import Decimal as D
assert 'Huawei Technologies Co., Ltd.' in p(1)
assert 'remaining two tokens' in p(5)
assert 'E2E latency is the sum of TTFT and decode time.' in p(6)
s=p(6).split('(e) OpenOneRec-8B, beam width 512, input length 1,024.')[1]
def row(label):
 return list(map(D,s.split(label,1)[1].split()[:3]))
total,first,rest=row('Our Solution ')
other,a,b=row('Custom vLLM ')
assert other==a+b
assert total-first-rest==D('0.8')
assert first+rest+D('0.10')<total-D('0.05')
print(first, '+',rest,'=',first+rest,'ms. E2E',total,'ms. Difference',total-first-rest,'ms.')
