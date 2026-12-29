# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p1074-yang.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='205d2e4d7a6033af024c8ddf5b04217b9af9a2307f69ce389fca59b685b82aef'
print('v19-p1074-yang PDF verified')
for ins in [45.2,45.3]:
    ratios=[989/16.5,913/16.5,1022/ins,2290/ins]
    print('insertion',ins,'four ratios',*[round(x,2)for x in ratios])
    assert [45<=r<=50.7 for r in ratios]==[False,False,False,True]
