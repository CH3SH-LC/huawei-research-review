# Public author manuscript https://arxiv.org/pdf/2606.16317v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260616317.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d5b78b7f92a314cb2f6be122b6624e241f41cfb2be5356ac1ccf4df57b450678'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'When λ = −8, the loss in each metric is less than 5%' in p(9)
assert 'When λ ≤−6, the accuracy loss is unacceptable' in p(9)
s=p(9).split('Wan2.2-5B FA3 ')[1]
a=list(map(float,s.split()[:8]))
b=list(map(float,s.split(' -8 ')[1].split()[:9]))
assert b[-1]==.8533 and '82.14 1.61' in p(7) and '81.38 1.61' in p(7)
for j in [2,3,5]:
 assert a[j]-b[j]-.001>.05 and -8<=-6
 print(a[j],b[j],(a[j]-b[j])*100,(1-b[j]/a[j])*100)
