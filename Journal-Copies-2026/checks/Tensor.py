# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Tensor.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='efa7470335b03953cc1b66bdac15d1cdb42c8441b1379889a18ef119c32d41af'
print('Tensor PDF verified')
from itertools import product
coords=list(product(range(2),repeat=3))
def entry(abc,idx):return int(abc==idx) # three identity column factors
all_terms=[sum(entry(abc,idx) for idx in coords) for abc in coords]
paired=[sum(entry(abc,(k,k,k)) for k in range(2)) for abc in coords]
print(all_terms,paired)
assert all_terms==[1]*8 and paired==[1]+[0]*6+[1]
