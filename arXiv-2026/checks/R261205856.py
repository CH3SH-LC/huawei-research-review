# Public author manuscript https://arxiv.org/pdf/2612.05856v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261205856.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d1878d50077d02e62d9bb88750eb973ca72931cb8eff9e2e4cb7839a6d6e67d6'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'Lutfi Samara∗' in p(1) and 'Mate Boban∗' in p(1)
assert 'Fig. 4 presents ten measured' in p(5)
with fitz.open(pdf) as d:
 labels=sorted((round(r.y0),round(r.x0),s) for s in ('Time [s]','Time [2]') for r in d[4].search_for(s))
 print(labels)
 assert len(labels)==10 and len(set(y for y,x,s in labels))==2
 assert [i for i,(_,_,s) in enumerate(labels) if s=='Time [2]']==[7]


assert 'the four sides of a rectangular sheet' in p(4)
assert 'm=1' in p(5) and 'Fmn = cos' in p(5) and 'πVmn' in p(5)
assert 'V2n = rπ λ (D1mn + D2mn −rm) (25)' in p(5)
print('Eq. (22) needs V1n at m=1, Eq. (25) gives V2n.')
