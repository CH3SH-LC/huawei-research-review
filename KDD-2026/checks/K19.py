# FDABench: A Benchmark for Data Agents on Analytical Queries over Heterogeneous Data
# https://arxiv.org/pdf/2509.02473v3
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K19.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9a887441ca0d357af0b623cafa79456db7c9aa80b3f98315a5c036480e450319'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 6]}
def page(n):return text[n]
assert 'Huawei' in page(1)

t=page(6).split('Table 3:')[1].split('Table 4:')[0]
assert 'DeepAnalyze suffers the steep' in page(6)
rows=re.findall(r'\b[EMH] (0\.\d+) (0\.\d+) (0\.\d+) (0\.\d+) (0\.\d+)',t)
assert len(rows)==18
names=['MLE-STAR','Teable','DeepAnalyze','Taiji','AOP','AgenticData']
for j in (2,4):
 d={}
 for i,name in enumerate(names):
  x,y=float(rows[i*3][j]),float(rows[i*3+2][j])
  d[name]=(x-y,(x-y)/x)
 print(j,d)
 if j==2:assert all(max(d,key=lambda k:d[k][i])=='AgenticData' for i in [0,1])
assert 1-.315/.655>1-.325/.645

