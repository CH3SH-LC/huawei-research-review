# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'RealisticTritonBench.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4075a7e23a5e2294b24694dfd7e84782a850d4517418d427da4296112435e05e'
print('RealisticTritonBench PDF verified')
rates=[8181,9090,9090,10000,10000]
avg=F(sum(rates),500)
counts=[round(F(r*11,10000)) for r in rates]
assert avg==F('92.722') and sum(counts)==51
assert all(round(F(i*10000,55))!=9394 for i in range(56))
print('mean %, counts, pooled %, gap in percentage points',float(avg),counts,5100/55,93.94-5100/55)
