# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'ODDA.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2c896b8fa317d02fff81ceffefccad8176e8fde37b9ff284049ba9078ae8585c'
print('ODDA PDF verified')
cols={'U5':[7596,21120,17460,65345], 'H7':[8300,24338,16898,67210], 'N7':[348,584,354,756]}
text={'N6','H7','U5'}
assert text-set(cols)=={'N6'} and set(cols)-text=={'N7'}
matches=[(label,v) for label,values in cols.items() for v in values if F(515,100)<=F(v,67)<F(525,100)]
assert matches==[('N7',348)]
print(matches,float(F(348,67)))
