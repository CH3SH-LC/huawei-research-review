# https://arxiv.org/pdf/2612.16865v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261216865.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='bae04d2a5020807acae0e82f37448950a966fda327d747fe89647e307170df3c'
with fitz.open(pdf) as doc:
    assert len(doc)==37
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 17, 22, 23, 24, 25, 28]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261216865 PDF verified')
assert 'A query is solved when every deterministic' in p(4)
assert 'Reuse chains use three seeds' in p(28) and 'also use three seeds' in p(28)
assert 'Paired analyses average differences over matched target queries after averaging seeds' in p(24)
assert 'the accuracy of a query is first averaged over its seeds' in p(24)
assert 'third vs. first query 111 +0.09' in p(25)
assert 'updated vs. old experience 38 +0.12' in p(25)
def hits(tag,n,cells):
    assert f'{tag} {n} {cells}' in p(23)
    result=[]
    for value in cells.split():
        k,=[x for x in range(n+1) if abs(F(x,n)-F(value))<=F(1,200)]
        result.append(k)
    assert len(result)==3
    print(tag,result)
    return sum(result)
a=hits('Reuse chains, run 1',37,'0.35 0.41 0.41')
c=hits('Reuse chains, run 3',37,'0.51 0.49 0.43')
b=hits('(B0), after the change',38,'0.53 0.58 0.61')
d=hits('(B2), after the change',38,'0.74 0.66 0.68')
assert (c-a,d-b)==(10,14)
assert (round(F(c-a,111),2),round(F(d-b,114),2))==(F(9,100),F(12,100))
assert (111,38) not in [(37,38),(37*3,38*3)]
print('pairs after averaging: 37,38 / by seed: 111,114 / published: 111,38')
