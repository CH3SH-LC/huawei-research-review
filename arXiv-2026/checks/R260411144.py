# https://arxiv.org/pdf/2604.11144v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260411144.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='97c16ff1fbbafa2a560c61c001d8645b30cfb04b462b4cf7d07853f9afa22e28'
with fitz.open(pdf) as doc:
    assert len(doc)==20
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7, 14, 15]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260411144 PDF verified')
import re
assert 'average performance across all 20 datasets' in p(6)
assert 'KECTAC 57.9 59.0 40.3' in p(6) and 'TAC 55.2 55.4 37.2' in p(6)
assert '✓ 56.5 54.9 36.9' in p(7)
def means(page,tag):
    rows=re.findall(tag+r'((?: \d+\.\d){15})',p(page))
    assert len(rows)==4
    v=[F(x) for row in rows for x in row.split()]
    print(tag,[float(sum(v[j::3])/20) for j in range(3)])
    return [sum(v[j::3])/20 for j in range(3)]
a=means(14,'KECTAC')
b=means(14,' TAC')
c=means(15,'ARI ✓')
assert a==list(map(F,'58.190 59.150 40.455'.split()))
assert b[0]==F('55.17') and c[2]==F('36.765')
assert all(abs(x-y)>F('0.10')for x,y in zip(a+[c[2]],map(F,'57.9 59.0 40.3 36.9'.split())))
