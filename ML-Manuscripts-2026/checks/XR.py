# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'XR.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8e40e8a2adf7deb1be14583eddc46dfce7b8cfa0c4f87f8cb44182446a8c125c'
print('XR PDF verified')
tree=(44,51,77)
svm=(55,45,79)
xgb=(43,56,60)
assert svm[-1]-tree[-1]==2 and svm[-1]-.5>tree[-1]+.5>xgb[-1]
assert all(v[-1]>max(v[:2])for v in (tree,svm))
print('hybrid BAC difference',(svm[-1]-tree[-1])/100)
