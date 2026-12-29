# Public author manuscript https://arxiv.org/pdf/2611.07976v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261107976.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='71d611f057a94e157fd60af2e21557a2b8f3ba76cb69668aa580acf149a0ba40'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Manyi Zhang2 Xianzhi Yu2' in page(1) and '2Huawei Technologies Ltd.' in page(1)
 assert 'one representative run per benchmark' in page(7)
 assert 'comparison in Table 1 uses seed 42' in page(21)
 for term in ['without filtering questions','830 questions','824 questions','4,326 questions','Success is the fraction of evaluated questions','success-rate denominator']:assert term in page(17),term
 rows=re.findall(r'Succ\. \(%\) ↑ ((?:\d+\.\d ){7})',page(7))
 assert len(rows)==4
 labels='DeepSearch Lingua-2 ACON Rerank QRHead SideQuest QRAE'.split()
 bad=[];truncated=[];gain=0
 for n,row in zip((830,100,824,4326),rows):
  data=list(map(D,row.split()))
  gain+=data[-1]-data[0]
  for label,v in zip(labels,data):
   t=int(10*v)
   # nearest tenth with both endpoints included
   if not any(abs(2000*k-2*t*n)<=n for k in range(n+1)):
    bad.append((n,label,t))
    k=t*n//1000
    print(n,label,v,'between',k,100*k/n,k+1,100*(k+1)/n)
   if not any(1000*k//n==t for k in range(n+1)):truncated.append((n,label,t))
 assert bad==[(830,'DeepSearch',138),(830,'ACON',121),(824,'Lingua-2',412),(824,'ACON',395),(824,'SideQuest',389)]
 assert (830,'Rerank',147) in truncated
 print('Uniform truncation fails:',truncated)
 assert 'DeepSearch 53.2 151.0 1981k 54.9' in page(7) and 'QRAE 53.0 134.7 1453k 55.3' in page(7)
 assert (gain+D('53.0')-D('53.2')+D('55.3')-D('54.9'))/6==D('2.35')
