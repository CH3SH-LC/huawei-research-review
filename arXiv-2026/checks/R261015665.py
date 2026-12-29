# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261015665.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'e30eb25ccd548849a94908961c358ecb1f1efee35ac3ba9bad97c91661e4a6d6', 'PDF version mismatch'
print('R261015665', 'PDF SHA-256 OK')
# Table 2, Chinese singing. Units of 0.0001. SoulX-Singer, Vevo2, AnyEdit
cer=[8919,1780,587]
f0=[4197,3326,4027]
assert min(cer)==cer[2] and f0[0]>f0[2]>f0[1]
assert f0[0]-f0[2]==170
print('AnyEdit minus SoulX-Singer', (cer[2]-cer[0])/10000, (f0[2]-f0[0])/10000)

# Tables 3 and 4, AnyEdit vs Vevo2, lower better
assert all(a>b for a,b in [(0.0770,.0686),(.1184,.1031),(.386,.196)])
levels=[-5,0,5,10,15,20]
base=[.0896,.2029,.3367,.4496,.5497,.6238]
ours=[.3360,.4587,.5586,.6306,.6968,.7410]
assert len(levels)==len(base)==len(ours)==6 and all(a>b for a,b in zip(ours,base))
print('SNR levels in text minus table',9-len(levels))
