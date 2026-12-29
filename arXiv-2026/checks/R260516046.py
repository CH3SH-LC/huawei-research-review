# Public author manuscript https://arxiv.org/pdf/2605.16046v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260516046.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0720c8aaab54e2809d7382ee7642966a19537da33ec4d92f19c87aa228dd22bd'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Highlight loss w/o type embedding' in p(16)
s=p(16).split('Type Emb.')[1].split('0.604')[0]
marks=[c for c in s if c in '✓✗']
rows=[''.join(marks[i:i+4]) for i in range(0,len(marks),4)]
assert len(rows)==6 and rows[-2:]==['✓✓✗✓','✓✓✓✓'] and '✓✓✓✗' not in rows
print(rows)
