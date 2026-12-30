# https://arxiv.org/pdf/2603.16590v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260316590.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c77bb012bd004e1c23d5e4602ef6479510c4dea65b6425d82d5e1b241d7b2d23'
with fitz.open(pdf) as doc:
    assert len(doc)==30
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260316590 PDF verified')
import re
rows=[list(map(F,v.split()))for v in re.findall(r'(?:\d{2,3}\.\d{2} ){6}\d{2,3}\.\d{2}',p(11))]
assert len(rows)==33
bad={j:sum(r[:5])/5 for j,r in enumerate(rows) if abs(sum(r[:5])/5-r[5])>F('.01')}
assert bad=={4:F('72.44'),19:F('71.828'),30:F('64.39')}
mix=[(2*x+3*y)/5 for x,y in zip(rows[25],rows[31])]
assert all(a-b>F('.01')for a,b in zip(rows[30][:5],mix)) and mix[5]-rows[30][5]>F('.01')
print(bad,list(map(float,mix[:6])))
