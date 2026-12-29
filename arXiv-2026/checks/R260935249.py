# Public author manuscript https://arxiv.org/pdf/2609.35249v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260935249.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c1be003521720977a30810d3b8f529236ca20a028e1ff90b35f22d9bdc987614'

with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Huawei' in page(1)

 assert 'our full-benchmark Spatial Forcing run (66.2%/58.9%)' in page(6)
 assert 'Per-task results for every policy we evaluated ourselves are in Section VIII, Table VIII' in page(6)
 assert 'Spatial Forcing 98.5 66.2 58.9' in page(7)
 assert '50-task dataset' in page(10) and 'for every policy we evaluated ourselves' in page(11)
 assert 'spatial forcing' not in page(16).lower()
 for n,tasks,width in [(16,50,7),(17,80,4)]:
  text=page(n)
  body,avg=text.split('Average')
  values=[float(a) for pair in re.findall(r'(\d{1,3})/(\d{1,3})',body) for a in pair]
  printed=[float(a) for pair in re.findall(r'(\d+\.\d)/(\d+\.\d)',avg) for a in pair]
  assert len(values)==2*tasks*width and len(printed)==2*width
  assert all(0<=v<=100 and v%5==0 for v in values)
  means=[sum(values[i::2*width])/tasks for i in range(2*width)]
  assert all(abs(a-b)<=.050001 for a,b in zip(printed,means))
  print(n,list(zip(means[::2],means[1::2])))
  if n==16:assert (66.2,58.9) not in list(zip(means[::2],means[1::2]))
 assert round(sum([.351,.173,-.130,.032,.400,.471])/6,3)==.216
