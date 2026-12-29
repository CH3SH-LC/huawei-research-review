# https://arxiv.org/pdf/2607.10911v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260710911.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2394335280180f715a85d1abffad92fa26a5ea279473c3a6c3a06e34221a1dd6'
with fitz.open(pdf) as doc:
    assert len(doc)==20
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 7, 17, 20]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260710911 PDF verified')
assert 'Huawei Ireland Research Centre' in p(1)
assert 'on both EX (76.7%) and EM (76.7%)' in p(4)
assert 'SmBoP+GAZP 0.767 0.765' in p(7)
assert '0.767 EM 0.75 0.546 0.688 0.765' in p(17)
assert p(20).count('SmBoP+GAZP 0.767 ')==2
assert 'SmBoP+GAZP 0.767 0.766 0.766' in p(20)
a,b,x=map(F,['0.765','0.767','0.766'])
assert a+F(1,2000)<b-F(1,2000) and a<x<b
print('EM changes in percentage points',100*(x-a),100*(x-b))
