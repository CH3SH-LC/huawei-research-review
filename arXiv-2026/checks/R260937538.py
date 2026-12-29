# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260937538.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'c62aa9a7b39a1f309cd1b07f6bcfe11a5c5489c77c5b30c5ba90075d61968ce4', 'PDF version mismatch'
print('R260937538', 'PDF SHA-256 OK')
# pp. 9 and 19
gap=F('95.5')-F('91.6')
bounds=[64*(gap+d)/100 for d in (-F('0.1'),F(0),F('0.1'))]
print('HBM GB lower, central, upper',list(map(float,bounds)))
assert bounds[-1] < 3
print('TPS ratio',571.4/451.2,'TPOT reduction',1-55/91)
# p. 18 Table 3, S2 and S3 bandwidth in units of 0.0001 GB/s.
rows=[(930307,908505),(676668,937022),(444206,831734),(219380,747369),
      (974847,988166),(832732,1022639),(539419,941647),(287019,844718),
      (1042751,1006043),(844470,1023319),(587102,1006075),(291469,940896),
      (1066558,1042904),(858649,1029668),(580890,1032277),(298066,1034507),
      (1084312,1049474),(858342,1032037),(592252,1055702),(404595,1027434),
      (1084119,1054712),(844850,1033840),(768601,1065611),(750018,1039796)]
best=max((F(b,a),i) for i,(a,b) in enumerate(rows))
upper=max(F(2*b+1,2*a-1)for a,b in rows)
assert best[1]==15 and F('3.465') < best[0] < upper < F('3.475')
print('S3/S2 peak',float(best[0]),'upper',float(upper))
