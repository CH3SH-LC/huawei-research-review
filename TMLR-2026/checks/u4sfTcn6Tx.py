# Standard library, Python 3. No network, training, or inference.
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'u4sfTcn6Tx.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b01b5b5de79e095f8d910b1beaf0b13e72f7a512469f1f91dae35470f6dc63a0'
print('u4sfTcn6Tx PDF verified')
full={'Mamba2':5.16,'KDA':3.44}
hybrid={'Mamba2':2.62,'KDA':2.21}
assert max(hybrid.values())==2.62 < 5 < max(full.values())
assert F(7,28)==F(1,4)
d=1024
major=28*(d*128*(16+8+8+16)+3*d*3072)
total=major+d*151936
assert (major,total)==(440401920,595984384)
print('peak ratios full, hybrid',max(full.values()),max(hybrid.values()))
print('principal matrices, with tied embedding',major,total)
