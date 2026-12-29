from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A024.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b5e0c71b85c15954158018d754a60b8422d0a0323b07be79763f8da3032ce4b9'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
from math import exp
assert 'H(u, v) = α · exp −β' in p(5) and 'S = F(X) ⊙H' in p(5)
assert 'selectively attenuates the spectral center' in p(5) and 'D(u, v)' in p(5)
h=[.8*exp(-(d/.5)**2) for d in [0,.5,1]]
assert h[0]>h[1]>h[2] and round(h[-1],4)==.0147
print('centre to periphery',h)
for name,ref in [('DDRNet','Zhang et al. 2021'),('ACMNet','Qu et al. 2021')]:
 assert name+' ('+ref+')' in p(6)
 print(name,ref)
assert '2021. DDR- Net: Fast point cloud registration' in p(9) and '2021. Acm-net: Action context modeling network for weakly-supervised temporal action localization' in p(9)
