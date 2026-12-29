# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260404142.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '4e9bccd1fbc03377406e11bc77ff6f10b0bc2d3d3bbe23058c6660438ebf8eaa', 'PDF version mismatch'
print('R260404142', 'PDF SHA-256 OK')
# Table 2, thousandths. Allow half a unit for inputs and half for output.
rows = [(738,574,289,391,621,315,488),(796,569,283,376,595,312,489),
        (769,578,412,405,644,312,520),(824,603,498,437,660,318,567),
        (838,613,545,447,675,320,573),(845,614,550,461,682,319,579)]
means = [F(sum(r[:6]),6) for r in rows]
assert [i for i,r in enumerate(rows) if abs(means[i]-r[6])>1] == [3]
print('means', [float(x/1000) for x in means])
print('lead from columns', float((means[3]-means[2])/1000))
# Table 1, intermediate checkpoints, task metric followed by five transfer scores
pairs = [([68,527,405,137,2224,335],[88,522,402,121,2235,349]),
         ([70,528,392,93,2231,330],[81,530,389,95,2239,338]),
         ([2219,544,413,109,2219,343],[2327,592,417,122,2327,359])]
assert all(b[0]>a[0] for a,b in pairs)
drops = [(i,j) for i,(a,b) in enumerate(pairs) for j in range(1,6) if b[j]<a[j]]
print('transfer drops, zero-based task and column after task metric', drops)
assert len(drops) == 4
print('Figure 3 panels a,b,c. Page 12 cites d.')
