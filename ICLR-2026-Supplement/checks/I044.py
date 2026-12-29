# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I044.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='274bd110494d3e45dfa5f29e6f73e4518d75ae7b2440a045987863fa7200e0fd'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1) and '2 Huawei' in p(1)
s=p(8).split('Table 1:')[1].split('RQ1:')[0]
pairs=[tuple(map(float,r)) for r in re.findall(r'\d+% (\d+\.\d) (\d+\.\d)',s)]
inverted=[(a,b) for a,b in pairs if a<b]
assert len(pairs)==108 and inverted==[(95.8,96.4),(86.9,88.4),(98.9,99.4),(72.1,74.0)]
assert 'No Both 76% 75.2% 77.2%' in p(10)
assert 'Full AROGS 81%' in p(17) and 'ARGOS 81%' in p(17)
print('Table 1',len(pairs),inverted,'Table 2',75.2,77.2,'Table 5 AROGS')
