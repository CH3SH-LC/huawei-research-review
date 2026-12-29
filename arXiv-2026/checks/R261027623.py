# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261027623.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'ef5e0596bb6d91ca738763a84d76c5e4b6c3014fc4656e6289082d4dce7391f6', 'PDF version mismatch'
print('R261027623', 'PDF SHA-256 OK')
# Table 3 in hundredths. AppWorld pair, BFCL-v4 pair, reported pair.
rows = [(1263,2456,1800,2700,1532,2578),(2736,4211,3475,4300,3106,4256),
        (3070,4561,3750,4600,3410,4581),(2500,4035,4025,4700,3263,4368),
        (3544,5263,4375,4900,3960,5082),(4074,5789,4250,5000,4162,5395),
        (4289,5702,4425,5500,4357,5601),(1363,2807,3125,3800,2244,3304),
        (2668,4386,3625,4400,3147,4393),(3171,4912,3775,4700,3473,4806),
        (2596,4386,3925,4800,3261,4593),(4009,5789,4725,5400,4367,5595),
        (5039,6579,4625,5400,4832,5982),(4912,6842,5175,5700,5044,6247)]
bad = [(i+1,j,F(r[j]+r[j+2],200)) for i,r in enumerate(rows) for j in (0,1)
       if abs(r[j]+r[j+2]-2*r[j+4])>2]
assert bad == [(13,1,F('59.895')),(14,1,F('62.71'))]
print('Qwen3-8B SeeUPO pass@4',float(bad[0][2]),'reported',rows[-2][-1]/100)
print('Qwen3-8B SCALE pass@4',float(bad[1][2]),'reported',rows[-1][-1]/100)
