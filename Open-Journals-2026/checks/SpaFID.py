# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'SpaFID.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='df840a4c3e35aba046de398a32d399a3943e2d367cae913d2257b59a8820b53e'
print('SpaFID PDF verified')
pairs=[(40,20),(90,72),(100,89)]
points=[a-b for a,b in pairs]
relative=[F(100*(a-b),a) for a,b in pairs]
assert points==[20,18,11] and relative==[50,20,11]
assert points[0]-points[-1]==9 and 50-11==39
print('percentage points',points,'relative percent',list(map(float,relative)))
