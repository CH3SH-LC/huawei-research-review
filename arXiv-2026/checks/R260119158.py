# Public author manuscript https://arxiv.org/pdf/2601.19158v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260119158.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='309391a15da2ed101732e67e91ad28ee1adf33645b4ba932d9184e7c1a8eb157'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for x,y,s,t in [('(h) GenRank 512 512 ','(i) +CAUSE 512 512 ','Impr. (h) w.r.t. (i) 512 512 ',7.89),('(p) GenRank (f) 64 64 ','(q) +CAUSE 64 64 ','Impr. (p) w.r.t. (q) 64 64 ',18.44)]:
 a,b=[float(p(3).split(h)[1].split()[0]) for h in (x,y)]
 assert s+str(t)+'%' in p(3) and round(100*(b/a-1),2)==t and a<b
 print(x,y,a,b,100*(a/b-1),100*(b/a-1))
assert 'Impr. (g) w.r.t. (d) 512 1,024 11.48%' in p(3)
assert '(g) +CAUSE 512 1,024 0.0068' in p(3) and '(d) HSTU 512 1,024 0.0061' in p(3)
assert round((.0068/.0061-1)*100,2)==11.48
