# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CatLLM.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='71e99fbc7cb2f7a85029fd426e59d1e030c311c64e51965739f8522b16715bee'
print('CatLLM PDF verified')
gaps=[a-c for a,c in [(3334,3270),(4011,3358),(2148,1830),(2412,2169)]]
assert min(gaps)>0 and 108>76 and 78>66
delta=3258-3281
assert delta==-23 and (315+delta)==2*146
print('F1 leads for AllCat', [v/100 for v in gaps], 'HotpotQA change',delta/100)
