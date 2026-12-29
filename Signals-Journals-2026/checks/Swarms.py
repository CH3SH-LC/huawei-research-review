# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Swarms.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='88b1e8ba9d664a83cb6dce8e71834b93670b9aaa8e1b27f3c3f2c744bb4dfab8'
print('Swarms PDF verified')
P=10**(-4.6/10)
for users in (1,2,300):
 for carriers in (1,16,256):
  ratio=users*carriers*F(1,carriers)
  assert ratio==users
 print(users,P*ratio)
assert .346<P<.348 and 104<P*300<105
