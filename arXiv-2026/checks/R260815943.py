# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260815943.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '3f642d2943651fc2e40b57d364412cff659363553a972005ae30c027f78e4bcb', 'PDF version mismatch'
print('R260815943', 'PDF SHA-256 OK')
# Times in the last displayed unit. Each may vary by half a unit.
for pp,a,b,y in [(2,10414,9927,'4.90'),(4,24196,22495,'7.56'),(8,2633,2375,'9.80')]:
    def fits(f):
        lo,hi = f(2*a-1,2*b+1),f(2*a+1,2*b-1)
        return lo<=F(y)+F('0.005') and hi>=F(y)-F('0.005')
    reduction = lambda x,z: F(100*(x-z),x)
    throughput = lambda x,z: F(100*(x-z),z)
    assert fits(reduction)==(pp==8)
    assert fits(throughput)==(pp!=8)
    print('PP, time reduction %, throughput gain %:',pp,float(reduction(a,b)),float(throughput(a,b)))
