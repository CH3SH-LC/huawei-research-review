# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260105903.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '3b7d14c9bd6f61017c6ba9e0230b33b59d6177518a17f48f33fa9330081c694c', 'PDF version mismatch'
print('R260105903', 'PDF SHA-256 OK')
# Table 5. Mean and deviation in hundredths of one percentage point.
entries=[(4587,52),(3953,105),(4293,9),(4620,75),(4493,52),(4687,96),(4700,71),(4533,19),(4747,9),(4640,28),(4580,16),(4700,0),(4740,90),(4673,75),(4933,74)]
def compatible(mean,sd,d):
 totals=[n for n in range(1501) if 3*(2*mean-1)<=40*n<3*(2*mean+1)]
 assert len(totals)==1
 t=totals[0]
 # Each count deviation is bounded by sqrt(d) times SD in count units.
 r=math.ceil(math.sqrt(d)*(sd+.5)/20)+1
 for x in range(t//3-r,t//3+r+1):
  for y in range(t//3-r,t//3+r+1):
   z=t-x-y
   if not all(0<=v<=500 for v in [x,y,z]):continue
   s9=sum((3*v-t)**2 for v in (x,y,z))
   if 9*d*(2*sd-1)**2<=1600*s9<9*d*(2*sd+1)**2 or sd==s9==0:return True
 return False
assert [e for e in entries if not compatible(*e,3)]==[(4740,90)]
assert not compatible(4740,90,2)
for d in (3,2):
 print('divisor',d,'S interval',d*(.895/.2)**2,d*(.905/.2)**2)
