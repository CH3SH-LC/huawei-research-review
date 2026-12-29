# https://arxiv.org/pdf/2604.02852v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260402852.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3b97c76c31a89a96929fdf7a2567106b20faaccae8932aa0e7dc662b57590c16'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6, 8, 10]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260402852 PDF verified')
import re
assert 'consistently outperforms baselines across all metrics' in p(10)
for t in ['DSC-33B 1 12 10 0 2 1','QWC-7B 0 5 11 0 2 2','QWC-32B 6 12 26 0 4 5','RAST-7B - - 27 - - 5','DSC-13B 0.55']:
    assert t in p(10)
assert '6.7B and 33B' in p(5)
assert 'DCBench 125' in p(5) and 'IMCBench 20' in p(5)
assert 'proportion of compilable translations' in p(6)
rows=re.findall(r'(?:DSC|QWC|RAST)-[0-9.]+B((?: \d+\.\d){9})',p(8).split('Table 4:')[0])
assert len(rows)==6
def possible(v,n):
    return [k for k in range(n+1)if abs(100*F(k,n)-F(v))<=F(1,20)]
for j,row in enumerate(rows):
    r=row.split()[::3]
    matches=[possible(x,n)for x,n in zip(r,(125,20,145))]
    print(j+1,r,matches)
    if j==3:assert r==['44.5','100.0','52.2'] and matches==[[],[20],[]]
    else:assert all(matches)
