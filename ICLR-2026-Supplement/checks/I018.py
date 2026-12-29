# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/4078c8b648dc107aedbdf561dd4edc2a-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I018.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='906f2062fec4687d2ba6373db01ff86254e5e330c293f1a50a070e389a1eb09f'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I018 PDF verified')
assert '(6)' in p(6) and '(7)' in p(6)
a='Tindex(sdg), where sdg is the collective KV size.'
b='Tindex(sdc).'
assert p(7).index(a)<p(7).index(b)
print(p(7)[p(7).index(a):p(7).index(b)+len(b)])
