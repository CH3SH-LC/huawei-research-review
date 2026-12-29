# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261006011.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'f9c6235ce3e991ad778c5c09520b4abf814d1366671a209e0a751c1585abd660', 'PDF version mismatch'
print('R261006011', 'PDF SHA-256 OK')
# p. 9 Table 5, left of slash, suffix-only then full, in hundredths.
for temp,base,full,claim in [
    (0,[912,962,857,734,636,668],[946,997,869,741,639,675],5),
    (1,[823,760,548,607,559,458],[824,779,541,636,567,473],4)]:
    diffs=[b-a for a,b in zip(base,full)]
    count=sum(d>0 for d in diffs)
    assert count==claim+1 and sum(diffs)>0
    print('T',temp,'deltas (hundredths)',diffs,'count',count,'paper',claim)
