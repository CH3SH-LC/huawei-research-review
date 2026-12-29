# Fate: Fast Edge Inference of Mixture-of-Experts Models via Cross-Layer Gate
# https://arxiv.org/pdf/2502.12224v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W07.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3a13f86484b11f4969c675ae1bd0cae18afe754cad093141fc48d251e88d9bbc'
with fitz.open(p) as pdf:
 assert len(pdf)==14
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 10, 11]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '2.6 1.5 2.2 1.4 3.7 2.1 Low-end PC' in page(10)
assert '2.3× speedup over Load on Demand' in page(11)
for base,fate in [(2.6,3.7),(1.5,2.1)]:
 print(fate/base,(fate+.05)/(base-.05))
 assert (fate+.05)/(base-.05)<1.49

