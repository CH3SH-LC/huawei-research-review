# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'RankTuner.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3ba62852b0e48cbb00be2d592c823e1f4324c88098adcd2ceb635317f090227b'
print('RankTuner PDF verified')
# Columns in the printed order. All inputs are percentage points.
data=[
[[3.16,2.54,5,3.81,3.56,4.38,2.08,13.64,13.73],
[3.90,2.12,5.12,5.23,.85,6.27,.68,5.04,7.30],
[5.47,7.18,4.64,7.10,5.15,7.45,4.74,5.12,5.12],
[6.94,4.51,9.88,8.83,4.37,10.38,1.30,13.73,13.73],
[8.46,9.53,9.41,10.63,8.52,11.53,5.43,12.26,12.26]],
[[12.38,14.50,13.44,16.72,11.97,16.11,7.34,13.00,12.99],
[-.51,-6.70,-2.99,-2.42,-2.83,1.57,2.16,5.09,5.09],
[-1.01,-7.25,-3.32,-2.55,-3.39,-1.31,-3.79,-.96,.91],
[11.93,8.77,10.85,14.70,9.48,17.43,5.46,13.11,13.56],
[11.50,8.30,10.67,14.60,8.99,15.01,1.02,6.68,6.68]]]
for table,(c,p,a,pp,pa) in enumerate(data,2):
 for name,v,reported in [('MPPI',p,pp),('MPAI',a,pa)]:
  for i,(x,y,r) in enumerate(zip(c,v,reported),1):
   bounds=[(x+s)*(y+t)/100 for s in (-.005,.005) for t in (-.005,.005)]
   assert max(bounds)<r-.005 or min(bounds)>r+.005
   print(table,name,i,x*y/100,r)
vals=[x*y/100 for x,y in zip(c,a)]
assert vals[5]<0<vals[8]==max(vals) and pa[5]>pa[8]
