# DECKBench: Benchmarking Multi-Agent Frameworks for Academic Slide Generation and Editing
# https://arxiv.org/pdf/2602.13318v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K13.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0686d082232ae5e761c8f16567d97a5d99234d485905a669d1a1287906ae5de'
with fitz.open(p) as pdf:
 assert len(pdf)==13
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'faithfulness and slide fidelity scores' in page(7)
assert all(s in page(8) for s in ['90.528 0.534','208.330 0.535','191.731 0.538','14.982 0.691 0.591','45.646 0.691','28.220 0.693'])
assert .534<.535<.538 and .691<.693
print('Faith. gaps',round(.538-.534,3),round(.693-.691,3))

