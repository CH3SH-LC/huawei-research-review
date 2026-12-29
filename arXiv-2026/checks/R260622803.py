# Public author manuscript https://arxiv.org/pdf/2606.22803v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260622803.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dadbc6b6fd6b00f6869ee62780e2da8fac4006cf0c2e2b2d97560977e45adb3b'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'win rate is greater than the loss rate' in p(9)
rows=[list(map(float,s.split())) for s in re.findall(r'(?:Win|Tie|Loss) ((?:\d+\.\d+ ){6})',p(18))][:9]
for i,target in enumerate([100,105.25,100]):
 sums=list(map(sum,zip(*rows[3*i:3*i+3])))
 assert sums==[target]*6
 print(i,sums)
