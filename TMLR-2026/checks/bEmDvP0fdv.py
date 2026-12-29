# Standard library, Python 3. No network, training, or inference.
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'bEmDvP0fdv.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='38fa2458c93e63c695fc43c5ac51d441cfcfd4abab68efef849fc8e7d8759c6a'
print('bEmDvP0fdv PDF verified')
total=sum([60,140,100,100])
a=sum([60,50,100,8])
b=sum([60,50,100,24])
assert a==F('0.545')*total==218 and a!=234
assert b==F('0.585')*total==234
print('without SPE, with SPE, gap',a,b,b-a)
