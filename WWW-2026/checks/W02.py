# Doc-Researcher: A Unified System for Multimodal Document Parsing and Deep Research
# https://arxiv.org/pdf/2510.21603v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W02.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='edc03be2ad64077b4e84aa6c64e07ce7c6e2ea20e7a89412073d358245e9f9d3'
with fitz.open(p) as pdf:
 assert len(pdf)==13
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7, 8, 11]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '3.4× better than MDocAgent' in page(8) and 'Shallow 15.8' in page(7)
assert '#Question 30 36 24 68 158' in page(11)
assert 50.65/15.75<3.22
matches=re.findall(r'Hybrid \(Jina\) Deep ((?:\d+\.\d ){7})',page(7))
assert len(matches)==6
for j,row in enumerate(matches):
 total,en,zh,*v=map(float,row.split())
 avg=sum(x*n for x,n in zip(v,[24,68,30,36]))/158
 print(total,round(avg,4))
 assert (abs(total-avg)>.100001)==bool(j%2)
print(50.6/15.8)

