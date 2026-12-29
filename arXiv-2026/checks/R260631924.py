# https://arxiv.org/pdf/2606.31924v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260631924.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1c3e3e099edba04f2c6f0e71705ee8b752fd34f035d54f769068bb97cf4bbfd7'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 9, 11, 12, 19]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260631924 PDF verified')
assert 'CreatiLayout [62]' in p(4)
assert all('creatilayout [63]' in p(n).lower() for n in (9,11,12))
assert 'Creatilayout:' in p(19).split('62. Zhang')[1].split('63. Zhang')[0]
assert 'Creatidesign:' in p(19).split('63. Zhang')[1].split('64.')[0]
print('62 CreatiLayout / 63 CreatiDesign')
