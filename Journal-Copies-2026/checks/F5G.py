# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'F5G.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1af35ecdf7b3846755dda226a14c5d8d13ece316e846ff077b622bd5aff71047'
print('F5G PDF verified')
value=950000
print('per minute if rate in packets/s',60*value,'per second if per minute',value/60)
assert value/F(value,60)==60 and value*60==57000000
