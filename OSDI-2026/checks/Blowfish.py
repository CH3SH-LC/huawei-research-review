# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Blowfish.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='315c152e2a6ac438fd1351c437b50fb151e8f954fc91b0e40f97ea94a6bca992'
print('Blowfish PDF verified')
for old,new,ratio,label,actual in [(36,14.5,2.48,53,60),(21,9.8,2.14,60,53)]:
    assert round(old/new,2)==ratio
    assert round(100*(1-new/old))==round(100*(1-1/ratio))==actual
    assert label!=actual
    print('speedup, reduction (%), implied baseline:',old/new,100*(1-new/old),new/(1-label/100))
