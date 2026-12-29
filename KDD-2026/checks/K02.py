# PilotANN: Memory-Bounded GPU Acceleration for Vector Search
# https://arxiv.org/pdf/2503.21206v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K02.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='df67746bf4c9e0e2da0421f7351b59808920f94dd7ae1e3a5a5513e14217357c'
with fitz.open(p) as pdf:
 assert len(pdf)==13
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5, 7]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert all(s in page(5) for s in ['668.8','44.2','189.0','233.2','3.3×'])
assert 668.85/(44.15+188.95)<2.88
assert '4,229 17,796' in page(7)
print(668.8/(44.2+189),17796/4229,17796/4229*1.69/2.81)

