# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260506113.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '759db3b64f2a5e8d5612cf25ac0fd1d8dcbf43c4116ebebcaf51036558ba43db', 'PDF version mismatch'
print('R260506113', 'PDF SHA-256 OK')
# Table 1 in tenths of a millisecond and tokens per second
for latency,tput,gap in [
([852,832,840,832,793,780,780,787,788],[811,847,836,843,943],7),
([903,891,893,893,833,781,773,821,823],[706,771,794,785,854],48)]:
 assert min(latency[7:])-min(latency)==gap
 assert min(latency[7:])<min(latency[:5])
 assert max(tput[:4])>tput[3]
 print(gap/10,'ms',[round(100*(tput[4]/base-1),1) for base in (tput[3],max(tput[:4]))])
