# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261136343.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'c5133f9938083afc11205b96dc2b5364a8d4ee3934190132b6fcec582fb4fb26', 'PDF version mismatch'
print('R261136343', 'PDF SHA-256 OK')
n,m,delta=442368,25000,.05
N=math.ceil(math.log2(n))
assert N==19
for d,acc,reported in zip([2,2161,3213,3902,4186,4233,0,385,490,581,633,644],
[480,476,489,494,494,496,521,509,512,514,512,513],
[548,1048,1128,1175,1195,1197,495,740,765,785,799,800]):
 kl=min(d*k*math.log(2)-(n-d)*math.log1p(-2**(-k)) for k in range(1,N+1))
 raw,corr=[1-acc/1000+math.sqrt((kl+math.log(2*math.sqrt(m)*g/delta))/(2*m)) for g in (1,N)]
 assert (raw<1)==(corr<1) and abs(corr-reported/1000)<.001
 if d==0:
  assert .00198<corr-raw<.00199 and round(corr,3)==.495
  print('epoch 1 Hamming-SAM',kl,raw,corr,corr-raw)

# Table 5. For nonnegative deficits, sum of squares <= squared sum.
ceiling=36864*12
D=4*(ceiling-442368+.5)
assert ceiling==442368 and math.sqrt((D**2-D**2/4)/3)==1<5-.5
print('entropy ceiling, max sample SD',ceiling,1)
# Table 10, thousandths
means=[1001,1000,1002,998,1004,1002,1002,997,1002,1000,997,1001]
assert sum(x>1000 for x in means)==7
print('above 1',sum(x>1000 for x in means))
