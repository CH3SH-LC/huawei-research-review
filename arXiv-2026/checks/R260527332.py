# Public author manuscript https://arxiv.org/pdf/2605.27332v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260527332.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9fcf40a0fa75035f1ad7a4db15143fbd5fcfc94ee162905a4fb81d05f121870b'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'FlowVQA [10] Public 40 21.35' in p(4) and '200 samples total' in p(6)
assert 'TABLE VI: Cross-dataset' in p(9)
print('expected',40*5*2*2,'published node count',40*21.35)
# Pass the downloaded repository root as argv[2] for the workbook check.
files={'FlowVQA_Result_Qwen3/results_all_batches_003423.xlsx': '01b7a51bff07ac5f8e19ac2101836bdcba7022948b413a7ee649aed21e8e6726', 'FlowVQA_Result_Qwen3/results_all_batches_022120.xlsx': 'bec4823e172b921dd8a95ca8e33ddfd0637ef8055eb647e66a4a8abe79fe3bfa', 'FlowVQA_Result_Qwen3/results_all_batches_113645.xlsx': '6cd11a2d64ff700faa0c958e945a9da8df363b3c6237ee7711f0e57f1ad7613b', 'FlowVQA_Result_Qwen3/results_all_batches_125738.xlsx': 'c6c34bab3ef4966d69bf52a661d2ebad97098f1162751afb08ced486a1fb6378', 'FlowVQA_Result_Qwen3/results_all_batches_131927.xlsx': 'e8a6631ae8d556ed1bbcd94ed94cbe7586b0dc1487564880bcdd57ac9732d76d', 'FlowVQA_Result_Qwen3.5/results_all_batches_015322.xlsx': 'a43459859e5a5f31fa42e2470fdb272749c6284c1d424e8b11704c145a252368', 'FlowVQA_Result_Qwen3.5/results_all_batches_141524.xlsx': '66629f3f2bcf8c00f535f5ef726f2a079ef194249162bb9b9acc2b67098e9321', 'FlowVQA_Result_Qwen3.5/results_all_batches_144018.xlsx': 'a67b0275bdce653caa1af5c838dd44747dd0e70b0a191ba918da98621869212b', 'FlowVQA_Result_Qwen3.5/results_all_batches_201229.xlsx': '60f47ad41f154d9df88797ef092307415d6bf528fc0e5b1a7ffe6e6e29e527ea', 'FlowVQA_Result_Qwen3.5/results_all_batches_223450.xlsx': 'a3e7f2cfc7ce4c86c594a3c52d94408d1e4ac4d2a748fe22961f9a69709a8c75'}
root=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'N71'
if not root.is_dir():
 print('PDF only. To recompute workbook totals supply the repository root from','https://github.com/ZhifeiDou/EdgeFlow-RE2026/tree/24d2b95d634ed7b61e2e778ecce890589173d9bd')
 sys.exit(0)
for rel,h in files.items():assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==h
from zipfile import ZipFile
from xml.etree import ElementTree as ET
def rows(path):
 with ZipFile(path) as z:
  ss=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
  out=[]
  for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iterfind('.//{*}row'):
   cells={}
   for c in row.findall('{*}c'):
    v=c.findtext('{*}v')
    if v is None:continue
    cells[re.sub('[0-9]','',c.attrib['r'])]=ss[int(v)] if c.get('t')=='s' else v
   if cells:out.append(cells)
  return out

from collections import defaultdict
groups=defaultdict(list)
nodes={}
for f in [root/rel for rel in files]:
 data=rows(f)
 assert data[0]['C']=='node_count_gt'
 seen=set()
 for r in data[1:]:
  group=r['A'].split('_')[1]
  assert group in ['baseline','canny']
  key=(group,r['B'])
  assert key not in seen
  seen.add(key)
  g=(f.parent.name,group)
  groups[g].append(r)
  n=int(float(r['C']))
  assert nodes.setdefault(r['B'],n)==n
print('GT',len(nodes),sum(nodes.values()))
for g,rs in groups.items():
 sums=[sum(round(float(r[c])) for r in rs)for c in 'CDEF']
 vals=[]
 for a,b,c in [('C','E','G'),('D','F','J')]:
  ng,np=[sum(round(float(r[k]))for r in rs)for k in (a,b)]
  tp=sum(round(float(r[a])*float(r[c]))for r in rs)
  vals+=[f'{100*v:.2f}%'for v in (tp/np,tp/ng,2*tp/(np+ng))]
 print(g,len(rs),*vals)

 assert ' '.join(vals) in p(9)
assert len(nodes)==40 and sum(nodes.values())==869
assert [len(x) for x in groups.values()]==[193,193,199,200]
print('missing released records',800-sum(map(len,groups.values())))
