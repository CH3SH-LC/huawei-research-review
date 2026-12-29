# Public author manuscript https://arxiv.org/pdf/2610.25517v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261025517.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2027be1325fa6292db10400cff34f0b5afe3ef4b2c0e7a45d394a0b15895dbe3'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Guile Wu1' in p(1)
assert all(x in p(8) for x in ('7-Scenes (Sparse) 7-Scenes (Dense)','0.032 1.6 0.033 28.7','0.033 1.5 0.032 4.5','0.033 1.5 0.032 4.4','(0.032) under sparse sampling','the most accurate method in the dense setting'))
v=list(map(float,re.findall(r'\b\d+\.\d+\b',p(8).split('VGGT ',1)[1].split('accuracy and runtime')[0])))
assert len(v)==90
for c in (6,8):
 a=v[c::10]
 print('CD',a)
 assert min(a)==.032
 assert [i for i,x in enumerate(a) if x==min(a)]==([2] if c==6 else [7,8])
