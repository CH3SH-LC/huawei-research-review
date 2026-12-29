# Public author manuscript https://arxiv.org/pdf/2610.23950v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261023950.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='cc68b702812eb17fabc0f1e3f98a325a6fa00e081885398919b65fc8430177d6'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'both correctness and speedup' in p(1)
assert 'Level 2 (2 to 13 of 31 Pass@1)' in p(8)
t=p(9).split('35B row in Table 1')[0]
assert 'mixed segment reward' in t and t.count('our harness')==6
assert '12 7 7 2 3 3 3 3' in t and '18 12 16 5 13 7 4 4' in t
assert 'GRPO 66 26 23 19 2 2 2 0 0' in p(8) and '73 23 22 35 7 3 10 0 0' in p(8)
print('L2 gain',10/31,'Fast@1 totals',23+7,26+2)
