# https://arxiv.org/pdf/2603.07197v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260307197.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='bb457f4cd55f248911fd0996b34a330598cd15e6492076f08be82e92eb54ec6f'
with fitz.open(pdf) as doc:
    assert len(doc)==26
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 16, 17]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260307197 PDF verified')
assert 'n ∈{2, 4, 8, 16}' in p(16) and 'outperforms the EMA baseline across all settings' in p(17)
with fitz.open(pdf)as doc:
 draws=doc[16].get_drawings()
 for x in (138.44,232.39):
  pts={a['color'][0]>.9:a['items'][0][1].y for a in draws if a['rect'].width>48 and a['color'] and len(a['items'])==3 and abs(a['items'][0][1].x-x)<.1 and a['rect'].y0<207}
  print('page x, blue y, orange y',x,pts[False],pts[True])
  assert pts[False]+10<pts[True]
