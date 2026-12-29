# https://arxiv.org/pdf/2611.05565v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261105565.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a233c0d2a9f5e29238c0df5613deda666cfb5c693cf76428dfe35305f76086ad'
with fitz.open(pdf) as doc:
    assert len(doc)==26
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 20]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261105565 PDF verified')
assert 'every pairwise difference is at most one item in 206' in p(20)
assert 'p = 0.10 3 0.510' in p(20) and 'p = 0.50 3 0.481' in p(20)
gap=F('.510')-F('.481')
assert gap-F('.001')>F(1,206)
print('Gap in item equivalents',float(gap*206))
