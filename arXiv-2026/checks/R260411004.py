# https://arxiv.org/pdf/2604.11004v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260411004.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='00c3a94c90bf16eaea1323ef476281922a42e3856b5361b6bf84bb8b73c0e891'
with fitz.open(pdf) as doc:
    assert len(doc)==26
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 8, 9, 16]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260411004 PDF verified')
assert 'every method suffers a consistent drop in accuracy' in p(9) and 'A: Accuracy' in p(7)
vals=[F(p(j).split('Linear Probe ')[1].split()[0]) for j in (7,16,8)]
assert vals[0]<vals[1]<vals[2] and vals[2]-vals[0]==F('.06')
assert 'PANDA 0.40 0.31 0.25 0.24' in p(8) and 'Linear Probe 0.43 0.28 0.21 0.14' in p(8)
print(list(map(float,vals)))
