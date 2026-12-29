# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Metro.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='33e6db4520ba3e2c2956c117c70e45a46140a39637d21a1900427d1d02aa127d'
print('Metro PDF verified')
left=set(range(4))
right=set(range(4,8))
pairs={(a,b) for a in left for b in right}
exits={(a,b) for a,b in pairs if (b-a)%8 in (1,7)}
ratio=F(len(pairs),len(exits)*7)
print(sorted(exits),len(pairs),ratio,float(ratio-1))
assert len(exits)==2 and ratio==F(8,7)>1
