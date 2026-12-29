# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261224868.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'd0ad7d0b4137b6b0df4de8eb7ecd821baefea6b3cfc6a2b42315969220b23c3a', 'PDF version mismatch'
print('R261224868', 'PDF SHA-256 OK')
# Page 8, Table 5 in thousandths. Last column is Overall.
rows = [(886,843,302,418,199,530),(880,845,304,423,198,530),
        (880,848,305,430,200,533),(882,852,304,428,201,534),
        (882,879,311,438,200,542),(881,856,305,418,201,536),
        (880,879,311,438,200,542)]
means = [F(sum(r[:5]),5000) for r in rows]
assert [i for i,r in enumerate(rows) if abs(1000*means[i]-r[-1])>1] == [5]
print('means',[float(m) for m in means])
print('lead',float(means[-1]-means[-2]))
assert means[-1]-means[-2]==F('0.0094')
ref = {34:'2304.07193',35:'2304.07193'}
assert ref[34]==ref[35]
