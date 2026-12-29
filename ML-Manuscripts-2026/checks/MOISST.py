# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'MOISST.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d018847cc42b760c7e59c3301802c76f2cf15db50f5de40e67b629651b2551c4'
print('MOISST PDF verified')
origin=(22.08,.788,.482)
base=(22.32,.800,.441)
def better(a,b):return [s*(x-y)>0 for x,y,s in zip(a,b,(1,1,-1))]
for v,k in [((22.36,.803,.433),3),((22.15,.796,.471),0),((22.25,.799,.465),0)]:
 print(v,better(v,base))
 assert all(better(v,origin)) and sum(better(v,base))==k
