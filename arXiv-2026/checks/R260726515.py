# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260726515.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '0963fd15a43226dc12741d07bcdaae1fd8df9bbe6a702c248841a8d732babeb5', 'PDF version mismatch'
print('R260726515', 'PDF SHA-256 OK')
# Table 4 in hundredths of a point, gaps represented as positive magnitudes.
base=[2729,1208,6453,7459]
rows=[
[1615,1114,729,479,5516,937,5940,1519],
[70,2659,10,1198,2336,4117,5351,2108],
[1343,1386,864,344,5375,1078,6467,992],
[677,2052,490,718,4133,2320,4359,3100],
[1448,1281,896,312,5562,891,6902,557],
[1344,1446,760,448,4351,2101,6430,1029],
[1406,1384,833,375,5328,1125,4789,2670],
[2073,656,854,354,5578,875,6895,564]]
out=[(i,j,x+y,b-x)for i,row in enumerate(rows)for j,(b,x,y)in enumerate(zip(base,row[::2],row[1::2]))if abs(x+y-b)>1]
assert out==[(5,0,2790,1385),(6,0,2790,1323)]
print(out)
