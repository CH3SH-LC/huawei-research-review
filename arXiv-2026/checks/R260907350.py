# https://arxiv.org/pdf/2609.07350v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260907350.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e9d275290ea5c6bb66f6c33a720589395b6d717fc6ce8307246081eef770f416'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 10, 11]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260907350 PDF verified')
assert 'Movement Time Percentage' in p(8) and 'MTP is 23% higher' in p(10)
assert 'Fig. 5:' in p(11)
with fitz.open(pdf) as doc:
    images=doc[10].get_image_info()
    for y in [50,221]:
        assert any(abs(a['bbox'][1]-y)<2 and a['width']==2242 for a in images)
# Manual reading: MTP in the last group of Fig. 5(a) and 5(b).
a,b,d=F('49.7'),F('38.0'),F('0.05')
lo=100*((a-d)/(b+d)-1)
hi=100*((a+d)/(b-d)-1)
assert F('30.48')<lo<hi<F('31.10')
print('points, relative %, range, reverse %:',*[float(v)for v in (a-b,100*(a/b-1),lo,hi,100*(1-b/a))])
