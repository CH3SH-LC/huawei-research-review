# https://arxiv.org/pdf/2604.01388v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401388.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='67e16b40bad8ece380788bd1e84a5603aa04492fc1b85863a7d2756ed1e31b76'
with fitz.open(pdf) as doc:
    assert len(doc)==26
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 11, 12, 15]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260401388 PDF verified')
assert all(s in p(11) for s in ['63.84% mIoU vs. 51.87%','LESV (ours) 63.40','LangSplatV2 [16] 51.80','LaGa [4] 32.50','Dr.Splat [11] 31.66','LESV (ours) 53.22'])
assert '53.22% vs. 31.66%' in p(12) and '21.56% mIoU over the leading' in p(15)
print([(x-y)/100 for x,y in [(6384,5187),(6340,5180),(5322,3166),(5322,3250)]])
