# https://arxiv.org/pdf/2611.17908v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261117908.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a6c267b41f049ee9ba661fd3294e966bfcc521be7e79aa0ef37a0d9a7543b5b3'
with fitz.open(pdf) as doc:
    assert len(doc)==15
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 12, 13]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261117908 PDF verified')
assert 'Agent RAG workload by 1.03×' in p(12)
assert p(13).count('1802.01436')>=2
with fitz.open(pdf) as doc:
 bars=sorted((r.x0,r.height) for x in doc[11].get_drawings() for r in [x['rect']] if x.get('fill') and 245<r.x0<285 and 6<r.width<7 and 105<r.y1<106 and r.height>20)
a,b,c,d=[h for x,h in bars]
assert (d-.5)/(b+.5)>1.06 and round(c/a,2)==1.39
print('RAG and codec',d/b,c/a)
