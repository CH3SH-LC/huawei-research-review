# GraphRAG-R1: Graph Retrieval-Augmented Generation with Process-Constrained Reinforcement Learning
# https://arxiv.org/pdf/2507.23581v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W11.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='370a117444c204808ee0960a432c21ba3d6ff25b240fdcc2201db13c445e133f'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 10, 12]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'relative F1 score increase of' in page(10) and 'approximately 69.50%' in page(12)
x,y=page(12).split('Dalk Original ')[1].split('+ 69.50%')[0].split('+GraphRAG-R1')
x,y=[list(map(float,row.split())) for row in (x,y)]
assert len(x)==len(y)==12
def gain(x,y):return (sum(y)/sum(x)-1)*100
print('F1',gain(x[::3],y[::3]),'all',gain(x,y))
assert min(b/a-1 for a,b in zip(x[::3],y[::3]))>12
assert round(gain(x,y),2)==69.5 and round(gain(x[::3],y[::3]),2)==2409.42

