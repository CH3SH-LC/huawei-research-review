# https://arxiv.org/pdf/2610.34537v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261034537.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='897531a84e91892fc5ec60a82fae43d807f6aaea19cc5f43e9eda09b52c67688'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R261034537 PDF verified')
assert 'performance increases mono- tonically' in p(8)
with fitz.open(pdf) as doc:
 pm=doc[7].get_pixmap(clip=fitz.Rect(425,135,492,188),matrix=fitz.Matrix(4,4))
 def row(x):
  z=[]
  for y in range(pm.height):
   r,g,b=pm.pixel(x,y)
   if r>200 and 112<g<227 and b<125:z.append(y)
  assert 0<len(z)<10
  return sum(z)/len(z)
 print('orange rows',row(10),row(225))
 assert row(225)>row(10)+8
