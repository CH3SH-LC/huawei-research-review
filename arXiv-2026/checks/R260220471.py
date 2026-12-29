# Public author manuscript https://arxiv.org/pdf/2602.20471v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260220471.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='32ab0b1475e45d160244f234751c63776b7e846ea91f498dc1aaaf64c63a29e5'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

from statistics import mean
assert 'computed as the averages over the sample images' in p(4) and 'F1 score of 0.941' in p(4)
rows=re.findall(r'Case [0-9]+ [0-9]+ 50 (.*?) ([0-9]{4}[.][0-9]+) ([0-9])',p(4))
cols=list(zip(*[map(float,re.findall(r'(?:^| )(0[.][0-9]+)',r[0]))for r in rows]))
assert len(rows)==10 and len(cols)==8
a,b=map(mean,cols[-2:])
assert b+.0005<.941-.0005 and (cols[3][0]+cols[5][0])/2+.001<cols[7][0]
print(cols[-1],a,b,100*(b/a-1))
