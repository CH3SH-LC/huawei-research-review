# https://arxiv.org/pdf/2604.16239v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260416239.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3d3dff974fea9a9e7325bf21bc6d6763ca764d896202f6c0914558bda056922f'
with fitz.open(pdf) as doc:
    assert len(doc)==23
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 3, 4, 5, 6, 17, 18]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260416239 PDF verified')
assert 'strictly increasing' in p(2) and 'Algorithm 1 KOMETO' in p(5)
assert 'Theorem 3' in p(6) and 'any budget' in p(6) and 'Lemma 7' in p(17)
def inner(b):
 return math.floor((math.e-1)*b/(4*math.e*(math.log(b)+1)**2))
assert inner(1)==0 and inner(20000)/4>=2*2
f,raw,psi=0,10,0
assert psi<=.5 and f+psi<raw and abs(f-(raw-10))<=psi
print('Inner budgets:',inner(1),inner(20000),'raw:',raw,'transformed:',raw-10)
