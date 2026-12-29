# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260517255.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '1f9d399a0f067df8bf36524a54b95ec72be45cf76ab65c9da578e38df751a5a1', 'PDF version mismatch'
print('R260517255', 'PDF SHA-256 OK')
# Table 9 in hundredths of a percent. Allow both rounding endpoints.
def possible(rate,n):
    return 2*abs(round(F(n*rate,10000))*10000-n*rate) <= n
others = [[514,707,951,1247,1542,1928],[578,848,1041,1285,1620,1967],
          [604,887,1234,1427,1697,1838],[296,360,553,798,1055,1170]]
kimi = [28,28,28,56,56,225]
assert [(i,t) for i,row in enumerate(others) for t in row if not possible(t,778)] == [(3,798),(3,1055)]
print('GPT-5.4 closest binary rates',100*62/778,100*82/778)
assert not any(possible(t,778) for t in kimi)
print('adjacent Pass@32 percentages',100*17/778,100*18/778)
print('compatible denominators up to 778', [n for n in range(1,779) if all(possible(t,n) for t in kimi)])
for c in range(33):
    assert 1-F(math.comb(32-c,32),math.comb(32,32)) == (c>0)
