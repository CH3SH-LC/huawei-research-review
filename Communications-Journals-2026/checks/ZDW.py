# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'ZDW.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9e108d08f3e403652f66cc3bddd8bf66376a2dd2d98abdaea759bf9b1ea1b866'
print('ZDW PDF verified')
pair=(1310-33,1310+33)
print(pair,1243-1310,pair[1]-1243)
assert pair==(1277,1343) and pair[1]-1243==100
