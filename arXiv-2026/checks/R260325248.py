# https://arxiv.org/pdf/2603.25248v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260325248.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='882d42485c2da7e1d0bd32cc8fc6a60b70340461e362a2c049c57aca5ffd36ef'
with fitz.open(pdf) as doc:
    assert len(doc)==5
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260325248 PDF verified')
import re
t=p(4).split('LoTTE Forum')[0]
rows=re.findall(r'(?:Lifestyle|Science|Writing|Recreation|Technology|Weighted Av\.) ((?:[0-9.]+ ){5}[0-9.]+)',t)
assert len(rows)==6
gap=[]
for row in rows:
 x=list(map(F,row.split()))
 gap.append(x[4]-x[2])
assert min(gap[:-1])-F('.1')==F('1.9')>0>gap[-1]+F('.055')
print('ColBERTv2PLAID minus ANCE:',[float(v)for v in gap])
