# https://arxiv.org/pdf/2605.05044v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260505044.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c553b155bc8b8ea702f0698c7a40741fceacdd011c9721f83a351242a7d1ba45'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260505044 PDF verified')
assert 'increases by 269%' in p(8)
for t in ['13 ms','205 ms','127 ms, representing a 59%', '62.060 166.956 130.707 34.56% 118.529 46.17%']:assert t in p(9)
ratio=F(205-127,205-13)
assert 100*ratio==F('40.625') and F(79,191)<F('.59')
a,b,c=map(F,'62.060 166.956 118.529'.split())
assert round(100*(b-c)/(b-a),2)==F('46.17') and round(100*(b/a-1))==169
print('saved %, remaining %',float(100*ratio),float(100*(1-ratio)))
