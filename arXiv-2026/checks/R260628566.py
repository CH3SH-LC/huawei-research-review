# Public author manuscript https://arxiv.org/pdf/2606.28566v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260628566.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='76f0ef492862cab702b8c5d3976c745c1dc7d991911b498a867af4dfce327cd3'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

from decimal import Decimal as D
def f(name):
 row=p(7).split(name+' ',1)[1].split()[:16]
 return list(map(D,row[1::2]))
x,y=f('Search-o1'),f('IRCOT')
assert x[-1]==D('23.6') and y[-1]==D('25.5')
delta=[a-b for a,b in zip(x[:-1],y[:-1])]
assert min(delta)-D('.10')>x[-1]-y[-1]+D('.10')
print(sum(x[:-1])/7,sum(y[:-1])/7,delta,x[-1]-y[-1])

assert '0.397 0.553 0.281 0.433' in p(7)
assert '0.536 0.697 0.416 0.580' in p(7)
assert '0.433 in reasoning quality (improving upon AutoRefine by 8.3%)' in p(8)
assert (0.4325/0.3975-1)*100>8.8
print('relative to baseline %',(0.433/0.397-1)*100,(0.580/0.536-1)*100)

assert 'seven complex multi-hop QA benchmarks' in p(1)
assert 'PopQA [28] are single-hop QA tasks' in p(6)
assert 'Single-Hop QA Multi-Hop QA' in p(7)
assert '49.2' in p(7) and '47.1' in p(7) and '4.6% 2.7%' in p(7)
assert (49.15/47.15-1)*100>2.75
print('PopQA',100*(49.2/47.1-1),100*(49.15/47.15-1))
assert '𝑀initial trees and 𝑛expansions per tree' in p(11)
assert '𝑀· 𝐵+ ·𝑛· 𝐵(𝐷−1)/2𝐷' in p(11)
M,n,D,B=2,3,2,100
c=B*(D-1)/(2*D)
print('printed and counted cost',M*B+n*c,M*B+M*n*c)
assert M*B+n*c==275 and M*B+M*n*c==350
