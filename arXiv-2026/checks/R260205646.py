# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260205646.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '4b6dc6c8a070820fdb206e05dfe931965bff0271609ca612ef2781d7f1f3ee34', 'PDF version mismatch'
print('R260205646', 'PDF SHA-256 OK')
# Table 15, p. 25, in thousandths
for name,vals,reported,ours in [
        ('Environment Chronos 2',[390,402,401,412],400,393),
        ('KR TimesFM',[445,448,457,463],452,448)]:
    mean = F(sum(vals),len(vals))
    print(name,'mean',float(mean/1000),'reported',reported/1000)
    assert mean-reported == F(5,4) > 1 and mean > reported > ours
