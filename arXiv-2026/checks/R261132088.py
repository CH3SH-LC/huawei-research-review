# https://arxiv.org/pdf/2611.32088v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261132088.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e479a6db6ee27ff8ae5d27f53f10572bc1f872dcee3b17b406bc73cb367a5188'
with fitz.open(pdf) as doc:
    assert len(doc)==37
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 12, 14, 19, 20, 21]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261132088 PDF verified')
assert all(v in p(12) for v in ['1,540','2,517','92.49%','93.77%','85.65%','1,283/1,319','126/221','125 with partial','96 with no'])
assert 'all 1,540 LoCoMo questions' in p(14) and '2,517-demand inventory' in p(19)
# Manual transcription of the five labels in Figure 4a, left to right.
def counts(n,pct):
    return [k for k in range(n+1) if abs(F(100*k,n)-F(pct))<=F(1,200)]
n=[1125,448,347,72,525]
r=['91.47','94.42','92.51','88.89','93.52']
c=[counts(a,y) for a,y in zip(n,r)]
assert c==[[1029],[423],[321],[64],[491]]
assert sum(n)==2517 and sum(x[0] for x in c)==2328 and counts(2517,'92.49')==[2328]
assert counts(1540,'85.65')==[1319] and counts(1540,'93.77')==[1444]
assert 1540-1319==125+96==221 and 2517-2328==189<221
print(c,'shortfall',221-189,'maximum %',100*(2517-221)/2517)
