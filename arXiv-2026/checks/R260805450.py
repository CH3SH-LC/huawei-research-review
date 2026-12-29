# Public author manuscript https://arxiv.org/pdf/2608.05450v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260805450.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='300f09f841546333b563b3eb630cb9523b0f340ed291f55dc7b5d1d6539f2830'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'lead is larger at every tighter tier' in p(14)
assert 'Lead is MOSAIK minus DDiT, in points' in p(14)
rows=re.findall(r'(\d+[.]\d) 0[.]\d{6} (0[.]\d{4}) (0[.]\d{4}) [+](\d[.]\d)',p(14))
assert len(rows)==4
q=[(float(c)-float(b))*100 for a,b,c,d in rows]
assert min(q)>0 and q[-2]-q[-1]>.02
print(rows,q)
