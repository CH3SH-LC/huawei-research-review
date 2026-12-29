# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261040109.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '934291af54d7977c17314406d6aef56ddf8b0949eab208ae00189c8f8144ff4a', 'PDF version mismatch'
print('R261040109', 'PDF SHA-256 OK')
# Tables 1, 3, 4. Columns are naive, naive+, coupled. Rows FID, LPIPS, PSNR, SSIM.
for table,expected,rows in [
(1,1,[(18.3,10.3,8.5),(.112,.086,.088),(18.3,20.6,23.5),(.903,.911,.916)]),
(3,3,[(54.3,7.5,20.7),(.184,.041,.100),(20.5,29.3,30.1),(.873,.953,.927)]),
(4,2,[(13,10.5,8.8),(.106,.086,.092),(20.4,20.5,23.4),(.907,.911,.908)])]:
 lost=[]
 for (a,b,c),label,direction,unit in zip(rows,['FID','LPIPS','PSNR','SSIM'],[-1,-1,1,1],[.1,.001,.1,.001]):
  assert (c-a)*direction>0 and abs(c-b)>unit+1e-9
  if (c-b)*direction<0: lost.append(label)
 assert len(lost)==expected and 'PSNR' not in lost
 print(table,lost)
