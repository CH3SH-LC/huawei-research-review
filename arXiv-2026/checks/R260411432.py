# https://arxiv.org/pdf/2604.11432v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260411432.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='fdbfbcffa847070b5d45fe66854d1f3fd8d519a20d38b3b1856d1d11791830c8'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6, 7]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260411432 PDF verified')
assert '§Huawei' in p(1) and 'We use the Booster partition' in p(5)
assert 'At 256 nodes' in p(6) and 'Partition Nodes' in p(6)
for n,s,y in [(3456,'7.39%','7.41%'),(2978,'8.60%','8.60%'),(760,'33.68%','33.68%')]:
    assert str(n) in p(6) and s in p(7)
    value=round(F(25600,n),2)
    print(n,value,s)
    assert value==F(y[:-1])
