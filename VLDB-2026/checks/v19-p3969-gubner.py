# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p3969-gubner.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b15f793f289a7ef893db2e2a8b8394f2fc0a64a6755a41b9e065e1fb3bd0d158'
print('v19-p3969-gubner PDF verified')
import statistics
h=[21,18,25,26,24,8,27,22,70,46,14,17,63,18,23,28,18,47,30,30,86,19]
t=[117,102,236,982,493,38,246,451,1322,215,705,90,234,54,62,50,760,813,79,106,616,22]
assert len(h)==len(t)==22 and (sum(h),sum(t))==(680,7793)
r=[y/x for x,y in zip(h,t)]
assert (7793-.5)/(680+.5)>11.45 and (7793+.5)/(680-.5)<11.48
print('ratio of sums, arithmetic and geometric means',sum(t)/sum(h),statistics.mean(r),statistics.geometric_mean(r))
