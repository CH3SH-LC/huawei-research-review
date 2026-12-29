# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261029410.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '0c746c23ea20a852a2fe7a0614e4706c64d2bb660905cbc888a8058eb1855c8f', 'PDF version mismatch'
print('R261029410', 'PDF SHA-256 OK')
# Proposition 2, p. 27. Scalar algebra only.
# With one token the common log normalizer cancels in each margin.
slopes=[(1,1),(1,-1)]
logistic_first=-F(1,2)
logistic_second=F(1,4)
grad=tuple(logistic_first*sum(col)/2 for col in zip(*slopes))
assert grad==(-F(1,2),0)
# Both scores within a pair have identical log-normalizer curvature.
d2margin=0
d2loss=sum(logistic_second*y*y+logistic_first*d2margin for x,y in slopes)/2
assert d2loss==F(1,4)
print('gradient',grad,'coefficient of t^2',d2loss/2)
for t in (0.1,0.01,0.001):
    loss=(math.log1p(math.exp(-t))+math.log1p(math.exp(t)))/2
    print(t,(loss-math.log(2))/(t*t))
