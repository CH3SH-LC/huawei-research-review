# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CoreCapture.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3fe128618f606947bd29e258e659d407784e9302b6623e19de32f7b8e9adfb11'
print('CoreCapture PDF verified')
for full,temporal,semantic in [(800,723,362),(751,664,294)]:
    dropS=100*F(full-temporal,full)
    dropT=100*F(full-semantic,full)
    assert 9<dropS<12 and 54<dropT<61
    print('drop % removing semantic, temporal:',float(dropS),float(dropT))
