# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p4036-zeyl.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a33027b85f6e9f318e75ba6f9cfd0f4dfa5a1e2da8cf153abe142b69c7300770'
print('v19-p4036-zeyl PDF verified')
n,m=3,5
for j,k in [(2,5),(4,4),(8,8)]:
    flat=n*m*j*k
    shared=n*m
    assert flat//shared==j*k
    print(j,k,flat,shared,flat//shared)
