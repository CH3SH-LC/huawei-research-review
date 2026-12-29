# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p3468-yin.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3af3061b9e8004c24a2c4f545ad3d0ae6981efe7e9abba2a28d306aea9443802'
print('v19-p3468-yin PDF verified')
# PDF point coordinates. Map vertical marker positions near recall .95 to the labeled axes.
def value(y,low_y,high_y,low,high):
    return low+(low_y-y)*(high-low)/(low_y-high_y)
times=[value(y,151.98,98.98,10,70) for y in [132.04,145.03,107.39,119.66]]
counts=[value(y,233.29,185.37,50,500)for y in [190.52,209.70]]
assert 30<times[0]<35 and 16<times[1]<20 and 58<times[2]<63 and 43<times[3]<49
assert .34<1-counts[1]/counts[0]<.42 and 1-223142/450067>.50
print('approximate time in ms',times,'speedup',times[0]/times[1])
print('approximate counts in thousands',counts,'declines',1-counts[1]/counts[0],1-223142/450067)
