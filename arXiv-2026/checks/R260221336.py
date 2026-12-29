# Public author manuscript https://arxiv.org/pdf/2602.21336v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260221336.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='591ef4df7dbdcb2b1fa0fb5a0912de38e0e701478cefb947336b7128e4cfb1d1'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(4)
assert 'separately ranked (1, 2, ..., 8)' in s and '0.2 0.4 0.4 31.37' in s
rows=[list(map(float,y.split())) for y in re.findall(r'((?:\d+\.\d{2} 0\.\d{3} \d+\.\d{2} ){3}\d+) ',s)]
assert len(rows)==16
z=rows[8:];v=z[6];r=[]
for col,y in zip(zip(*z),v[:-1]):
 better=[q for q in col if q>y]
 assert len(set(better))==len(better)
 r.append(1+len(better))
print(v,r,sum(r))
assert sum(r)==33>v[-1]==32
