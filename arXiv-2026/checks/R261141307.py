# Public author manuscript https://arxiv.org/pdf/2611.41307v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261141307.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='338eeae349b309524a3c4259ede7a07354d383451690ccec32040bd0ff2ed641'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from fractions import Fraction as F
from math import comb
import unicodedata
def norm(n):
 return ''.join(unicodedata.normalize('NFKC',p(n)).split())
assert 'probabilityatmostα' in norm(6)
assert 'second contribution' in p(8)
assert 'default:8' in norm(10)
assert 'whilet<T' in norm(10) and 't←t+1' in norm(10)
assert 'wins=1,ties=0.5andlosses=0' in norm(10)
assert 'ornW+T−t<currKthScore' in norm(10)
assert 'viathestatisticalsignificanceconditionofline20' in norm(11)
assert 'P(Loss)≤1/3' in norm(11)
def tail(t,l):
 return sum(comb(t,j)*F(1,3)**j*F(2,3)**(t-j) for j in range(l,t+1))
alpha=F(1,20)
cut=alpha/2
win=F(2,5)
tie=1-win
# The best always ties in this event. The other first-round winner is W.
assert win+tie/2>tie/2
assert tail(1,1)>cut and 0+1>=1
assert tail(2,0)==1 and tail(2,1)>cut
for W_second in (0,F(1,2),1):
 W_mean=(1+W_second)/2
 assert 0<F(1,2)<=W_mean<=1
 # The highest mean lies in [W_mean,1]. W has at least one win.
 # The best has zero wins and zero rounds left, so is pruned for every order.
bound=tie*win*tie
assert bound==F(18,125)>alpha
subevent=bound*tie
leader=(1+F(1,2))/2
best=F(1,2)
assert subevent==F(54,625) and alpha<subevent<bound
assert 0<best<leader<1
print('Both pairs tie in round two (nested event):',float(subevent),'scores',float(leader),float(best))
print('Pruning probability at least',float(bound),'vs',float(alpha))


assert '𝑏(𝑘) ∈[0, 1]' in p(4) and 'reverse-U quadratic function' in p(11) and 'peaks near 1' in p(11)
assert '{10, 15, 20, 25, 30}' in p(11)
with fitz.open(pdf) as d:
 spans=[s for b in d[10].get_text('dict',flags=0,clip=fitz.Rect(494,351,526,375))['blocks'] for line in b['lines'] for s in line['spans']]
 y={s['text']:s['origin'][1] for s in spans}
 assert y['𝑘']<y['−']<y['ℓ'] and abs(y['1']-y['−'])<.3
for length in (10,20,30):
 k=length//2
 value=1.5-(2*k/length-1)**2
 print('Appendix E',length,k,value)
 assert value>1
