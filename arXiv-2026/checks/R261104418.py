# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261104418.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'a2357223631aaead2dade4416f5a37bfaa923d347f25ca387b7c286c337137e2', 'PDF version mismatch'
print('R261104418', 'PDF SHA-256 OK')
# Transcription from p. 7, sections 4.2 and 4.3, and pp. 51-52
whole='compared'
split='com -pared'
assert split!=whole and split.replace(' -','')==whole
protocol=['G_SC','G_PQ','G_O','Average']
tab2=['G_SC','G_PQ','G_O']
tab12editing=['G_SC','G_PQ','G_O']
assert tab2==tab12editing and set(protocol)-set(tab2)=={'Average'}
print(split,whole,set(protocol)-set(tab2))
