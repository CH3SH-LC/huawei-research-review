# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260523888.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'eeddb501cbddfee0b7c4c78e7d3c29558947a8252e50cbd52a9c9cfb3f5135e7', 'PDF version mismatch'
print('R260523888', 'PDF SHA-256 OK')
heading = 'contitioning'
body = 'conditioning'
diff = [(i,a,b) for i,(a,b) in enumerate(zip(heading,body),1) if a!=b]
print('page 8, position, heading, body',diff)
assert len(heading)==len(body) and diff==[(4,'t','d')]
