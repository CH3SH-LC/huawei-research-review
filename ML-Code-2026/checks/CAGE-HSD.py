# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CAGE-HSD.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='27c5eab18fbc99c31baebd7104abfb95ebf847188002c864bf3ca5c1e24d81b8'
print('CAGE-HSD PDF verified')
train=[11231,18418,13797]
test=[7465,12483,12445]
full=[a+b for a,b in zip(train,test)]
assert sum(full)==75839 and sum(test)==32393
fa=3534
rates=[100*fa/x for x in [sum(full),3*min(full),sum(test)]]
print('merged, upper bound on macro average, test only',rates)
assert [round(x,2) for x in rates]==[4.66,6.30,10.91]
