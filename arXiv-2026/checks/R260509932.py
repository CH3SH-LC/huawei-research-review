# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260509932.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '6878377f0ff580bc5e265c8822b3a4aaff94b248cf65d1f32d6e38960f6a5fb2', 'PDF version mismatch'
print('R260509932', 'PDF SHA-256 OK')
# Scores in tenths of a percent. Include both rounding boundaries.
def counts(t, n):
    return [x for x in range(n+1) if 2*abs(1000*x-t*n) <= n]
for t in (156,194):
    i = (t*198)//1000
    print(t/10,'adjacent rates',100*i/198,100*(i+1)/198)
    assert not counts(t,198) and counts(t,198*32)
assert counts(788,198) == [156] and counts(808,198) == [160]
print('relative gain from displayed rates (%)',100*(194-156)/156)
