# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'TBM.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='16dfad020d6c412b23187c50ca3d9031263960ec8116cdde22c259d51b01744f'
print('TBM PDF verified')
previous=set()
accumulated=previous.copy()
for decoded in ('A','B'):
 printed=previous|{decoded}
 accumulated.add(decoded)
assert printed=={'B'} and accumulated=={'A','B'}
L=12
threshold=1
R=30
accepted=L//(threshold+1)
bound=1-F(accepted,R)
print('distinct messages: max retained, min miss fraction, reported',accepted,bound,.081)
assert accepted==6 and bound==F(4,5) and bound>.081
