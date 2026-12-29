# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260101426.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'd76cd2919b494935feffb98a1a7f6050f95ef6289e7e0e53028f13b1abc989a8', 'PDF version mismatch'
print('R260101426', 'PDF SHA-256 OK')
# Figure 11a. PDF points, top-left origin. First three vector vertices.
full = [(116.791,177.119),(128.036,148.495),(139.282,137.045)]
subset = [(116.791,177.119),(128.036,148.495),(139.282,138.190)]
assert full[:2] == subset[:2] and full[2][1]<subset[2][1]
print('coincident K',[i for i,(a,b) in enumerate(zip(full,subset),1) if a==b])
# Figure 9a, 8B and Figure 11a, displayed percentages in tenths.
assert 458 < 460 and 496-468 == 28 and 496-476 == 20
print('Fig 9a deltas (pp)',(458-460)/10,(496-468)/10)
