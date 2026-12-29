# Public author manuscript https://arxiv.org/pdf/2608.07726v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260807726.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='20713054dcefe3b3bc9fdc2019cd58c943b2421c80273484854005eeff133fac'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'from 6.31% to 5.81%' in p(13) and 'five of the six' in p(13)
assert 'Lower is better for all metrics' in p(14)
t=p(14).split('Ablation VI:')[1].split('Ablation VII:')[0]
v=list(map(float,re.findall(r'(\d+\.\d+) \(±',t)))
assert len(v)==14 and (v[6],v[13])==(6.45,5.87)
better=[i+1 for i in range(6) if v[i+7]<v[i]]
assert better==[5,6]
print('lower errors in columns',better,'mean drop',round(v[6]-v[13],2))
