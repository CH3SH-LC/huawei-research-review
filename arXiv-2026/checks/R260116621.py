# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260116621.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'c53b7653cb0021dd584a638ccc21b7571e42e5a2abc307a968be4205bf4b89d5', 'PDF version mismatch'
print('R260116621', 'PDF SHA-256 OK')
# Table 11, Multi-MICRO, GPT-4.1. Hundredths.
base=[48,51,50]
rp=[69,65,63]
assert min(base[:2])<=base[2]<=max(base[:2])
lo=F(2*min(rp[:2])-1,200)
hi=F(2*rp[2]+1,200)
assert lo>hi and lo-hi==F(1,100)
print('rounded interval endpoints',float(lo),float(hi))
print('minimum displayed gain and reported gain',(min(rp[:2])-base[2])/100,(rp[2]-base[2])/100)

# Single-preference ACC in hundredths. Tables 11, 12 and 13 in printed order.
rows=[[2, 74, 30, 35], [6, 84, 24, 38], [33, 71, 63, 51], [66, 52, 50, 56], [22, 72, 82, 59], [38, 78, 82, 66], [42, 70, 90, 67], [70, 70, 78, 73], [26, 34, 92, 51], [28, 34, 96, 53], [46, 36, 100, 61], [70, 70, 90, 77], [6, 56, 94, 52], [12, 58, 82, 51], [28, 68, 94, 63], [50, 84, 94, 76], [2, 60, 52, 38], [16, 71, 45, 41], [16, 89, 30, 41], [66, 52, 50, 56], [10, 58, 60, 43], [48, 79, 62, 60], [52, 70, 58, 60], [60, 70, 82, 71], [8, 36, 88, 44], [24, 48, 84, 52], [24, 52, 96, 57], [70, 64, 90, 75], [4, 66, 68, 46], [12, 60, 76, 49], [20, 72, 70, 54], [54, 82, 96, 77], [46, 94, 60, 67], [38, 96, 66, 67], [2, 98, 88, 63], [78, 78, 62, 73], [2, 100, 96, 66], [4, 98, 98, 67], [0, 100, 100, 67], [72, 94, 98, 88], [6, 100, 100, 69], [2, 100, 100, 67], [0, 100, 98, 66], [70, 98, 100, 89], [7, 100, 100, 61], [8, 100, 100, 69], [0, 100, 100, 67], [72, 100, 100, 91]]
assert len(rows)==48
flag=[]
for n,(x,y,z,total)in enumerate(rows):
 if abs(x+y+z-3*total)>3:
  flag.append((11+n//16,1+n%16))
  print('table and row',flag[-1],(x+y+z)/300,total/100)
assert flag==[(11,3),(12,2),(12,3),(12,6),(13,13)]
