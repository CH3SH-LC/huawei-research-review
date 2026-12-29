# https://arxiv.org/pdf/2603.29933v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260329933.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6861052518c4be1f817007437c945e42c9898e6953c9cd067901c8837de19706'
with fitz.open(pdf) as doc:
    assert len(doc)==9
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 5, 6, 8]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260329933 PDF verified')
assert 'the worker first consumes' in p(3) and 'the worker then draws' in p(3)
assert 'EB k,n−1 + (ER k,n −Etotal k,n' in p(4)
for j in (4,6):assert 'ET k,n −(ER k,n + EB k,n)' in p(j)
assert 'previous' in p(5) or 'last global iteration' in p(5)
for j in (5,6):assert 'bi,n · ch(q) k,n' in p(j)
assert 'whether worker k actively transmits' in p(5)
capacity,start,harvest,demand=20,12,2,10
end=min(capacity,max(start+harvest-demand,0))
grid=max(demand-harvest-start,0)
printed=max(demand-harvest-end,0)
assert (end,grid,printed)==(4,0,4)
available=10-6*1
literal=10-6*0
assert available<5<=literal
print('grid',grid,printed,'available bandwidth',available,literal)
red=[]
for own,others in [('3.7',['3054.9','107.7','30']),('11.7',['3156.4','156.1','192.3']),('13.6',['2814.5','173.5','164.8'])]:
    assert all(x in p(8)for x in [own]+others)
    red.extend(100*(1-F(own)/F(x))for x in others)
assert round(sum(red)/9,1)==F('94.8')
print('mean grid reduction %',float(sum(red)/9))
