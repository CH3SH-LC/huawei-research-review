# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CFMoE.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='45d039423b316956b554aad4b6eecaf42fd208c1db36eec9da55d9235c977b07'
print('CFMoE PDF verified')
for before,after,shown in [(186,198,7),(128,145,11),(198,186,-7),(497,510,11)]:
    actual=after-before
    print('difference and displayed gain',actual/1000,shown/1000)
    assert abs(actual-shown)>1.5 and actual*shown>0
ecr=[(786,855),(385,522),(497,510),(619,754),(619,742),(732,798),(711,759),(320,456),(597,727),(400,666),(389,573),(715,814)]
deltas=[y-x for x,y in ecr]
assert min(deltas)==13 and max(deltas)==266 and round(sum(deltas)/12)==117
print('mean ECR difference',sum(deltas)/12000)
