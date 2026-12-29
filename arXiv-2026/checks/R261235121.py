# Public author manuscript https://arxiv.org/pdf/2612.35121v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261235121.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2e1de4892d0b58b49c78e47d43707caa0241729cdeaf9c9e4fa27d22b49d2d7a'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'attribute every page access to its source (local-buffer hit, pool hit, LFC hit, or PageServer fetch)' in p(7)
t=p(8).split('Accesses Buffer hits LFC hits Pool hits Fetches Absorbed')[1]
for label,gap in [('Baseline',13453),('UB-Pool',13140)]:
 total,*parts=map(int,t.split(label,1)[1].replace(',','').split()[:5])
 print(label,total,parts,sum(parts),total-sum(parts))
 assert total-sum(parts)==gap
 if label=='Baseline':base=parts[-1]
 else:assert round((1-parts[-1]/base)*100,1)==93.8


a=p(12).split('[34] ')[1].split('[35]')[0].strip()
b=p(12).split('[35] ')[1].split('[36]')[0].strip()
assert a==b and '10.1145/3722212.3724460' in a
print('Duplicate references 34 and 35:',a)

