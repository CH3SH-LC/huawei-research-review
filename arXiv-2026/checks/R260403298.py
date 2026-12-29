# https://arxiv.org/pdf/2604.03298v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260403298.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='604fcbd71b570f13ec0ed832c7c083728cf9b42170704f7fddd966530db96bee'
with fitz.open(pdf) as doc:
    assert len(doc)==17
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 10, 12]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260403298 PDF verified')
assert '1.31 (Optimal: 1.36, 5%↓)' in p(12) and '5% loss in compression ratio' in p(12)
assert '351 / 209 (Optimal: 361 / 214)' in p(12) and 'throughput even improves' in p(12)
assert '375.2 / 220.1 (Optimal: 377 / 216)' in p(12) and '367 / 213 (Optimal: 359 / 212)' in p(12)
loss=1-F(131,136)
upper=1-F(1305,1365)
print('relative loss and upper bound (%)',float(100*loss),float(100*upper))
assert upper<F('0.045')
assert '155.1 316.4' in p(10) and '80.1 215.6' in p(10)
assert 'Mistral(FP16)' in p(10) and 'Diffusion(FP16)' in p(10) and 'average throughput of 263 GB/s' in p(10)
print('Figure 9 upper bars, equal mean',(F('316.4')+F('215.6'))/2)
assert (F('316.4')+F('215.6'))/2==266
