# FuXi-Linear: Unleashing the Power of Linear Attention in Long-term Time-aware Sequential Recommendation
# https://arxiv.org/pdf/2602.23671v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K15.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9cca0adf83244db1897bb4d627c45550546025cb1c2b4c54373f19c244ffa6dc'
with fitz.open(p) as pdf:
 assert len(pdf)==11
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 6, 9]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'Accelerate library [21]' in page(6)
assert '[21] John P Kotter. 2012. Accelerate. Harvard business review' in page(9)
print('Reference 21: Kotter, Harvard Business Review')

