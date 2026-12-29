# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260719223.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'cddfaf7cdcd8765fa1cdc9e0fba3b5ce6e2fe6de0efb4a876eb848f96d5bbd1c', 'PDF version mismatch'
print('R260719223', 'PDF SHA-256 OK')
# C=32. Reported speedups in hundredths. AdaFlash first.
for table,a,b,dataset in [
    (1,[205,159,432,233,123,185],[204,160,430,226,123,183],'GSM8K'),
    (8,[207,184,176,148],[186,159,177,146],'OpenCodeInstruct'),
    (9,[190,149,174,137],[177,141,148,143],'CodeAlpaca')]:
    j=['MathQA','GSM8K','OpenCodeInstruct','CodeAlpaca'].index(dataset)
    assert a[j]<b[j] and sum(a)>sum(b)
    print(table,dataset,a[j]/100,b[j]/100,'means',sum(a)/len(a)/100,sum(b)/len(b)/100)
