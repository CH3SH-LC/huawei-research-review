# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260724062.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '5471192d9f012c3ece9268058131946d9b2e801bf35eae320e85678901ab781c', 'PDF version mismatch'
print('R260724062', 'PDF SHA-256 OK')
# Each pair gives selected-token training and inference probabilities in thousandths of a percent.
group=[[(7500,9000),(1000,2000)],[(10000,11250),(30000,31250)]]
def gap(t):
    return F(abs(t[0]-t[1]),100000)
Y=sum(sum(map(gap,response))/len(response) for response in group)/len(group)
X=F('0.025')
alpha=1-Y/X
assert Y==F('0.0125') and alpha==F(1,2)
a,b=group[0]
assert gap(a)>gap(b)
r1,r2=F(*a),F(*b)
assert 0<r2<r1<1
w1,w2=min(2,math.sqrt(r1)),min(2,math.sqrt(r2))
assert 0<1-w1<1-w2
print('absolute gaps',gap(a),gap(b),'adjustments',1-w1,1-w2)
