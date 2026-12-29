# Public author manuscript https://arxiv.org/pdf/2607.18060v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260718060.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8b267e934961fda7277cf6ec6fb7380769c8ac270e90a672a67540562f201673'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

from collections import Counter
import json
assert 'weighted by their official evaluation' in p(6)
text=p(6).split('Camera Light Overall',1)[1].split('91.9',1)[0]+'91.9'
nums=[int(round(10*float(x))) for x in re.findall(r'\b\d+\.\d\b',text)]
assert len(nums)==81
rows=[nums[j+1:j+9] for j in range(0,81,9)]
coeff=[-1,14,8,-3,-6,-7,-10,10,-8]
proof=[sum(c*(r[j]-r[-1]) for c,r in zip(coeff,rows)) for j in range(7)]
assert min(proof)>sum(map(abs,coeff))
print('Column certificates (tenths):',proof)
counts=[1550,1537,1525,1076,1601,1599,1142]
if len(sys.argv)>2:
 data=Path(sys.argv[2]).read_bytes()
 assert hashlib.sha256(data).hexdigest()=='faa87cce3e3ba434da01df7c77523a391b5f2912e4774330b0aa1be5f6a999e6'
 count=Counter(obj['category'] for group in json.loads(data).values() for obj in group)
 assert [count[k] for k in ['Robot Initial States','Language Instructions','Objects Layout','Background Textures','Sensor Noise','Camera Viewpoints','Light Conditions']]==counts
else: print('Using recorded counts. The independent column check does not require them.')
bad=[]
for j,r in enumerate(rows):
 total=sum(x*y for x,y in zip(r,counts))/sum(counts)
 print(j+1,round(total/10,4),r[-1]/10)
 if abs(total-r[-1])>1:bad.append(j+1)
assert bad==[5,7]
