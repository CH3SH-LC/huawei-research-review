# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AITurbo.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='05fa53a11c6a63778361fbbfbc6fe2efb5e50024484d4360c578ce35c5beabee'
print('AITurbo PDF verified')
# Tenths of a percentage point. Each model appears without and then with ZeRO.
gemini=[24,22,23,26,20,34]
aiturbo=[10,17,10,22,21,33]
delta=[a-g for a,g in zip(aiturbo,gemini)]
assert delta[4]==1 and sum(d<0 for d in delta)==5
print('AITurbo minus Gemini (percentage points)',[d/10 for d in delta])
seconds_gemini,seconds_aiturbo=9,10
assert seconds_aiturbo-seconds_gemini==1
