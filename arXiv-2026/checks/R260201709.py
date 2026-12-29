# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260201709.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '79834f23d80d5abc316900db5b26e0adef9ac2a7174d32e5e362f15befbac8ef', 'PDF version mismatch'
print('R260201709', 'PDF SHA-256 OK')
# Table 5, N = 1,3,5,8,10,12,15
calls=[(8124,4816,745),(17435,9425,2235),(25809,13676,3725),(38470,19854,5960),(46940,24097,7450),(55716,28471,8940),(64357,32814,11166)]
gaps=[t-a-s for t,a,s in calls]
assert min(gaps)>0 and gaps[2]==8408
art=[(799,171),(1795,503),(2689,830),(4643,1331),(5469,1658),(6023,2004),(7094,2433)]
rev=[(718,631),(2339,2005),(3659,3165),(5697,4883),(6745,5788),(8036,6855),(10770,9163)]
assert 2689-1415-830==444
assert all(2*s<t-80 for t,s in art) and all(2*s>t-80 for t,s in rev)
print(gaps,[[round(100*s/(t-80),1)for t,s in a]for a in (art,rev)])
