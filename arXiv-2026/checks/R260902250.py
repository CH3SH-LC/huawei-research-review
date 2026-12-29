# Public author manuscript https://arxiv.org/pdf/2609.02250v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260902250.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c8bd202fb09d464f20564a7f24604057914784680488848fbafe133776353a74'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Noah’s Ark Lab, Huawei' in p(1)
assert all(s in p(29) for s in ['NL long-trip','5.33±0.20 7.07±0.44','0.30±0.04 1.75±0.19','remaining 0.19-minute'])
remainder=707-533-(175-30)
assert remainder==29 and remainder-2>19
print('minutes',remainder/100)
