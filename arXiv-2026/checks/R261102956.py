# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261102956.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '5fe19cf7f9d4706a35d95f08755ed7d06d5a13fc7ecc08e242a8e9339c2b880f', 'PDF version mismatch'
print('R261102956', 'PDF SHA-256 OK')
# Table 2, p. 7. Integer ten-thousandths of AUROC.
res=[7285,8103,7535,7739,7077,7197]
epi=[6573,6827,6145,6797,6730,5431]
spec=[5627,5279,6600,5544,5456,7234]
wins=[a>max(b,c)for a,b,c in zip(res,epi,spec)]
assert wins==[True]*5+[False] and spec[-1]-res[-1]==37
print('Residual leads among three components',wins)
print('Manual evidence check: compare Table 3 and Findings on p. 8 with all of Appendix M on pp. 39-40.')
