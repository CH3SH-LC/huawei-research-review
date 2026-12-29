# https://arxiv.org/pdf/2609.18977v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260918977.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1595481c988a55cffe37854cf9033afeaa6a3a22fbd7e480f0f93ee5c7db517f'
with fitz.open(pdf) as doc:
    assert len(doc)==5
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260918977 PDF verified')
assert 'leaves the back-off unchanged' in p(3)
assert '36.2 dBm' in p(3) and '34.7 dBm' in p(3)
assert 'shaping 1.7 back-off 1.5 3.2 dB shaping 0.0 back-off 1.8 1.8 dB' in p(4)
a,b=F('3.2')-F('1.7'),F('1.8')-F('0.0')
assert a==F('36.2')-F('34.7') and b-a==F('0.3')>F('0.1')
print('Back-off (dB)',float(a),float(b))
