# https://arxiv.org/pdf/2610.28048v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261028048.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2334e7558966db0502d87b2c45185e0e5e6cf8d258f4cb5e4deadefdb6324b95'
with fitz.open(pdf) as doc:
    assert len(doc)==17
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 15]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261028048 PDF verified')
assert 'Qwen3-4B (non-thinking)' in p(6)
t=p(6).split('Qwen3-4B (non-thinking)')[1]
t=t.split('DeepSeek-R1-Distill-Qwen-7B')[0]
assert all(x in t for x in ('29.66 44.32','30.02 43.71','32.97 48.75','33.65 49.82','31.50 48.75','30.73 44.80'))
assert all(x in p(15) for x in ['Pass denotes the fraction of problems','279-problem','eight responses per problem'])
for pct,want in [('48.75',[136]),('49.82',[139]),('44.32',[]),('43.71',[]),('48.75',[136]),('44.80',[125])]:
    a=F(pct)
    n=math.floor(a*279/100)
    found=[k for k in range(280) if abs(F(100*k,279)-a)<=F(1,200)]
    assert found==want
    print(pct,found,'bracket',n,100*n/279,100*(n+1)/279)
