# Public author manuscript https://arxiv.org/pdf/2604.01025v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401025.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ada13a3836a6c793b60ec49e698c213ab9d3f90c2848a7bb9e503c78fb7eb1e5'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'T = Tinit + N' in p(9) and '5.9h 2.5h instruct 35.5h 2.6h think 112h 2.6h' in p(22)
assert 'data collection time' in p(22) and 'probe training time' in p(22)
for page,a,b,unit,g,c in [(9,5.9,2.5,.1,.78,11.1),(22,35.5,2.6,.1,3.07,11.5),(22,112,2.6,1,11.59,9.1)]:
 assert f'({c} evals)' in p(page) and f'k=0.05 Generative Evaluation, k={g}' in p(page)
 x=(a+b)/(g-.05)
 lower=(a+b-unit/2-.05)/(g-.05+.01)
 assert lower>c+.05
 print('crossing',x,'first cheaper count',int(x)+1,'lower bound',lower,'figure',c,'speedup',g/.05)
