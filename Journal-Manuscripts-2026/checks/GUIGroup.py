# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'GUIGroup.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9f8fcf14cf76360e5340410234d83e7a281bc73e7662c600d69dd680f2548d05'
print('GUIGroup PDF verified')
bases=[3046,2348,4670,4752,3668,1464,4802,2231]
variants=[3577,3804,5316,3474]
best=max(bases)
def gain(x,y):return round((x/y-1)*100,2)
values=[gain(5353,best),gain(5353,4752),gain(3474,3046)]
print(best,values)
assert best==4802 and sum(v<best for v in variants)==3
assert values==[11.47,12.65,14.05]
