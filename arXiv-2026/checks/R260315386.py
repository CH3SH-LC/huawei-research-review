# Public author manuscript https://arxiv.org/pdf/2603.15386v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260315386.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='916a0ec889296d473b9e68cf9899107dc10a0da4dc40a17700690fa96634ae4b'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'performance across all subtasks' in p(12) and 'Rel. Dir.' in p(12)
s=p(12).split('SpaceMind [30] ')[1]
a,b=s.split(' Ours ')
v=[float(b.split(k+' ')[1].split()[6]) for k in ['Qwen2.5-VL-7B','GPT-4o','GPT-4.1']]
print(a,v)
assert float(a.split()[6])==88.4>max(v)==87.3
assert '73.6 from SpaceMind [30] to 89.5' in p(10)
