# Public author manuscript https://arxiv.org/pdf/2606.30054v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260630054.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='21a87749d59f85b5eeef60ae4fdb22b4d1f0aea724a8043634b823735d355739'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from decimal import Decimal as D, ROUND_HALF_UP
extra=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'N401/ICLR2025.pdf'
assert hashlib.sha256(extra.read_bytes()).hexdigest()=='757d0d3c366d6a7012131b7f6f0d50b2b732bb6579f8925da5c8c6f26e20f119'
with fitz.open(extra) as d:s=' '.join(d[7].get_text().split())
ref='2.961 2.602 3.085 2.237 3.090 2.523 2.720 2.874 4.557'
assert ref in s and '4.292' in s and '2411.17188' in p(16)
rows=[list(map(D,x.split())) for x in re.findall(r'(?:\d\.\d\d ){9}',p(11))]
assert len(rows)==8 and 'CoMM-Minigpt-5 [7] ✓ 2.96' in p(11)
for i,row in enumerate(rows):
 avg=sum(row[:8])/8
 print(row,avg,row[-1])
 if i==3:
  assert avg==D('2.76125') and row[-1]==D('2.96')
  assert row[:8]==[D(x).quantize(D('.01'),ROUND_HALF_UP) for x in ref.split()[:8]]
 else: assert abs(avg-row[-1])<=D('.005')
