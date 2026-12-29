# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260915820.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'e190649f65165ff1cb54a30e45adb3cb95f5e34c92de7c517679669f8a762c5d', 'PDF version mismatch'
print('R260915820', 'PDF SHA-256 OK')
# Eq. (8): the union is contained in the full [0,r] rectangle.
area = F(11,10)**2
bound = area/area
hv = [F(t,10) for t in (1522,3365,3522)]
assert all(t>100*bound for t in hv)
change = 100*(hv[2]/hv[1]-1)
assert round(change,1)==F('4.7')
print('HV bound',bound,'Table 4 gain (%)',float(change))
assert round(100*(1-9816/10314),1)==4.8 and round(100*(1-9816/10791),1)==9.0
cold_table = [5006,4879,4997]
cold_figure = [5005,4879,4997]
print('cold differences in thousandths',[a-b for a,b in zip(cold_table,cold_figure)])
assert cold_table[0]-cold_figure[0]==1
