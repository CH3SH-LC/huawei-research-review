# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260934842.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '3aa06e7387b937b3f1fbd927a3a693f5f1e2ed5b292960eb27897d58c10102b8', 'PDF version mismatch'
print('R260934842', 'PDF SHA-256 OK')
mae = [910,911,989,883]
assert F(sum(mae),4)-F(1,2)>922+F(1,2)
print('Climate CALF MAE',sum(mae)/4000,'vs',0.922)
assert round(sum([1231,1227,1508,1177])/4000,3)==1.286
# MSE in thousandths, Table 1 in row order
u = [[203,852,239,1590,999,425,1378,755,858],
     [238,859,226,1054,902,445,1453,810,717],
     [236,853,231,1109,799,439,41618,885,703],
     [235,845,245,989,834,526,1411,819,1080],
     [255,847,224,1097,749,427,1299,674,709]]
b = list(map(min,zip(*u)))
w = [174,827,211,901,722,417,1302,672,660]
wo = [199,828,237,915,760,417,1423,690,694]
def reduction(b,s=0):
    return sum(1-F(2*x-s,2*y+s) for x,y in zip(w,b))*100/9
print('mean reduction (%)',*[float(reduction(b,s)) for s in (-1,0,1)])
assert reduction(b,-1)>F('4.35')
assert round(float(reduction(wo)),1)==5.1
