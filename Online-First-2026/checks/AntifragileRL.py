# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AntifragileRL.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a2f228d1b860592fe10dc13af557a04aab1a84f99cd725297eace450b346224e'
print('AntifragileRL PDF verified')
comparators=[104,92,96]
for x in [54,46]:
 print(x/100,(comparators[-1]-x)/100)
 assert x<min(comparators)
assert [comparators[-1]-x for x in [54,46]]==[42,50]
