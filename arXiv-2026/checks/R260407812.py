# Public author manuscript https://arxiv.org/pdf/2604.07812v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260407812.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='268a9b6534eb67395f7074e1f8bfa5d98275c43c7f9337cb2853595ca64af58f'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Zhenhua Dong Xianzhi Yu Yinfei Pan Huawei' in p(1)
assert 'number of visual tokens re- tained' in p(3)
assert 'pruning ratio r' in p(5) and 'M = ⌊M · r⌋' in p(5)
M=int(re.search(r'Upper Bound,All (\d+) Tokens',p(6)).group(1))
pairs=[tuple(map(int,t)) for t in re.findall(r'Retain (\d+) Tokens \(↓(\d+)%\)',p(6))]
assert M==1280 and pairs==[(512,60),(256,80)]
for kept,r in pairs:
 assert f'{kept} ({r}% pruning ratio)' in p(7)
 assert M*r%100==0 and M*r//100!=kept==M*(100-r)//100
 print('Pruned %',r,'formula',M*r//100,'table',kept,'complement',M*(100-r)//100)

assert 'DART[35]' in p(3) and 'requiring end-to-end training' in p(3)
assert 'DART [36]' in p(11)
refs=p(10).split('[35] ',1)[1].split('[37] ',1)[0].split('[36] ')
assert len(refs)==2
for item in refs:
 assert 'arXiv:2502.11494' in item and 'Duplication matters more' in item
print('Both references identify 2502.11494. Check the abstract and the project release manually:')
print('https://aclanthology.org/2025.emnlp-main.505/')
print('https://github.com/ZichenWen1/DART')
