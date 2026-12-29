# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'BiSMO.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='713e2e9ec1a915054d702defb8681e558e7ae59fc794f0bf1ebb2cda4fe943c3'
print('BiSMO PDF verified')
for b,r,B,R,stated in [
([17539,40455,55588],[12747,27788,37375],37861,25970,45.6),
([23944,58560,84402],[15249,37704,58424],55635,37126,50.1)]:
 assert all(x>y for x,y in zip(b,r))
 assert abs(sum(b)/3-B)<1 and abs(sum(r)/3-R)<1
 a=100*(1-R/B)
 avg=100*sum(1-y/x for x,y in zip(b,r))/3
 print('baseline reduction, average reduction, reverse, printed',a,avg,100*(B/R-1),stated)
 assert max(a,avg)<stated-10
