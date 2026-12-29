# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/25203d1cc8c58381eab578f4fcf9c4f8-Paper-Conference.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I065.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='db07fc1221edd13dda39f46d40506a361ef40a8d9cb9a9ed66a28960898f4407'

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
