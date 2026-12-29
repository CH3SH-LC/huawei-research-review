# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'DeepVerifier.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8c9f40d1f01c43688afe1366b69cb3523fee661e24fe5682cc9bdd784bb8294a'
print('DeepVerifier PDF verified')
def printed(p):return -math.log(p)-math.log(1-p)
for p in [.9,.1,.5]:print(p,printed(p),-math.log(p))
assert math.isclose(printed(.9),printed(.1)) and printed(.5)<printed(.9)
