# Public author manuscript https://arxiv.org/pdf/2602.10975v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260210975.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a676bd02a9c617fb608460f7ca5c96b75ac32645c924f9209c8f1a8960a6a6f6'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1)
x=p(18).split('Benchmark Full Implementation')[1]
rows,caption=x.split('Table 11:',1)
assert 'commit0' in rows and 'FeatureBench' in rows and 'SWE-Bench' not in rows
assert 'SWE-Bench and commit0' in caption[:90]
print(rows,caption[:65])
