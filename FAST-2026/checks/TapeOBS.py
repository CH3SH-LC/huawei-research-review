# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'TapeOBS.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e6835204002dc5adf7d6079a6f63998324a8a48032a65ea61e722ceb0ac52c3a'
print('TapeOBS PDF verified')
volume=80*360
t=F(23200,360)
ratio=t/(t+80)
assert volume==28800 and volume/1024==28.125 and round(100*float(ratio),2)==44.62
print('MB for half rate',volume,'transfer seconds at 23.2 GB',float(t),'rate fraction',float(ratio))
