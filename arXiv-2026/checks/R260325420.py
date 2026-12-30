# https://arxiv.org/pdf/2603.25420v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260325420.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9a7184974fef62bee159ebf65b3cded2989ddd657b482a2dfe6780a58c423dc2'
with fitz.open(pdf) as doc:
    assert len(doc)==14
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 8, 9]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260325420 PDF verified')
assert 'Met3R [5]' in p(7) and 'average the scores' in p(7) and '[5] Mohammad Asim' in p(9)
assert p(8).count('Met3R↑')==2
rows=[(597,481),(612,533),(624,578)]
for a,b in rows:assert f'0.{a} 0.{b}' in p(8)
for a,b,c in zip(*rows):
 assert a<b<c
 print('If displaying 1-MEt3R, original scores:',[(1000-v)/1000 for v in (a,b,c)])
print('Compare cited definition in Asim et al., p. 3, manually.')
