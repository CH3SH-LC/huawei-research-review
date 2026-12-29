# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'ALOD.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='77b50e5c3c5ec4fca914651a0d119abedae33037ffa0413d5f3d8eded846a91f'
print('ALOD PDF verified')
threshold,N=256,31
groups=math.ceil(F(threshold,N))
strict_multiple=N*(threshold//N+1)
assert groups==9 and groups%N!=0 and groups<threshold
assert strict_multiple-N<threshold<strict_multiple==groups*N==279
print('groups',groups,'next multiple',strict_multiple,'positions including auxiliary samples',groups*32)
