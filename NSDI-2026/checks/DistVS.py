# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'DistVS.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='176a04a1a52005ed30151dcee34607bfc663f939765d3724f03149d7363e7707'
print('DistVS PDF verified')
def gain(x):
    q=[14292,17007,12962,2207,17955]
    b=[x,7638,10087,1047,12815]
    return 100*(sum(F(i)/j for i,j in zip(q,b))/len(q)-1)
assert round(gain(9568))==70 and gain(F('9.568'))>29000
print('mean gain, percent',float(gain(9568)),float(gain(F('9.568'))))
