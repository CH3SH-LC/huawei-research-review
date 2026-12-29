# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'GR00T.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b2391264940eb450213b0d00c798ac6b35f7f66dd9f0e30f8b11465d688d24fc'
print('GR00T PDF verified')
print(256**2,224**2,256**2-224**2)
assert 256**2-224**2==15360
