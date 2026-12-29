# Thought-Augmented Planning for LLM-Powered Interactive Recommender Agent
# https://arxiv.org/pdf/2506.23485v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K07.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='dab1af1c8f77ca8f18233ade660ac6e3e9d9d0a4a8ce89c40f6ee95e8caad660'
with fitz.open(p) as pdf:
 assert len(pdf)==19
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7]}
def page(n):return text[n]
assert 'Huawei' in page(1)

t=page(7)
assert 'over the best baseline model' in t
raw=list(map(float,re.findall(r'0\.\d{4}',t.split('BM25 ',1)[1].split('Improv.',1)[0])))
assert len(raw)==13*9
ratios=list(map(float,re.findall(r'(\d+\.\d+)%',t.split('Improv.')[-1])[:9]))
assert ratios[0]==4.54 and ratios[6]==8.4
for i,published in enumerate(ratios):
 b=max(raw[i:-9:9]);x=raw[-9+i]
 assert x>b
 print(i+1,b,x,published,round(100*(x-b)/b,2),round(100*(x-b)/x,2))
 if i==0:assert 100*(x-b-.0001)/(x+.00005)>6

