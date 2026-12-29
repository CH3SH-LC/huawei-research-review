# Public author manuscript https://arxiv.org/pdf/2603.01012v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260301012.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4a84902c9ba98056b577e9fd32c7cb2352959624b2bf5a894b8febb739ff9011'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'baseline costs grow quadratically' in p(7) and 'quadratic cost growth' in p(12)
assert 'Claude 3.5 Sonnet Poe 2.60 13.00' in p(12) and '$0.041-$0.073' in p(12)
direct=[.083,.166,.333,.666,1.331]
fast=[.041,.045,.069,.057,.075]
for j,(a,b) in enumerate(zip(direct,fast)):
 n=32*2**j
 assert f'{a:.3f} {b:.3f}' in p(12)
 assert abs(a-n*1000*2.6/1e6)<.0005
 if j:assert 1.98<a/direct[j-1]<2.02
assert max(fast)>.073
print(1-fast[3]/direct[3],1-sum(fast[:4])/sum(direct[:4]))
