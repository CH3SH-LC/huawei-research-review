# Public author manuscript https://arxiv.org/pdf/2606.17905v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260617905.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9d8aa1ae6f7a8ecccd48d45ef37243d0bfdef1ec4d157cf2f4213f5f878dc212'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

w=[7,9,11,8,5,5,7,4,4]
assert 'Each of the 60 General templates contributes 50 items' in p(13)
assert list(map(int,re.findall(r' (\d+) •',p(9).split('Table 5:')[0])))==w
def means(v,k):
 assert len(v)==k*9
 return [sum(a*b for a,b in zip(w,v[j::k]))/60 for j in range(k)]
fail=[]
for n in (24,25):
 for seg in p(n).split('English Ch-Std Ch-Nat Ch-Col Ch-Rhet Ch-Pert ')[1:]:
  if 'General (3,000)' not in seg:continue
  table=int(seg.split('Table ')[1].split(':')[0])
  cells,total=seg.split('General (3,000)')
  v=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',cells)]
  vals=total.split()[:6]
  assert 'General '+' '.join(vals) in p(5)
  for j,(x,y) in enumerate(zip(means(v,6),map(float,vals))):
   if abs(x-y)>1:fail.append((table,j));print(table,j,x,y)
assert fail==[(21,5),(22,3),(22,5),(24,3),(26,2)]
assert 'weighted average' in p(16)
a=list(map(float,re.findall(r'\d+\.\d+',p(17).split('Basic connectives')[1].split('Table 13:')[0])))
assert len(a)==150
m=means(a[:135],15)
for j in [0,1,2,11]:
 print('Table 13',j,m[j],a[135+j])
 assert abs(m[j]-a[135+j])>.01
s=p(26).split('Subtype ')[-1].split('Table 33:')[0]
assert 'Qwen3-0.6B Qwen3-8B Qwen3-14B Qwen3-32B' in s
raw=[int(t) for t in re.findall(r'(\d+)(?:/\d+){5}',s)][2::4]
print('Table 33 English',raw,sum(raw)/8)
assert raw==[100]*5+[10,100,100]
assert 'Invalid inference 100 99.25' in p(24)
