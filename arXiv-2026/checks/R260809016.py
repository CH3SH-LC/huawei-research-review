# Public author manuscript https://arxiv.org/pdf/2608.09016v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260809016.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='42aad990df95fa647883b89aa63450fe6f355f85d4204ab7e6f8c95f2abab91c'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'macro-average NDCG@10/20 is 0.271/0.267, compared with 0.347/0.322 for PreGress in Table 4' in p(20)
assert 'best NDCG@10/20 on BK, FL, ID, WS, and YT' in p(15)
for j in (3,4):
 t=p(14).split(f'Table {j}.')[1].split(f'Table {j+1}.')[0]
 q=[]
 for name in ['GPPT','PreGress']:
  a=list(map(float,t.split(name+' ')[1].split()[:12]))
  if j==3: assert a[7]==(.4831 if name=='GPPT' else .4579)
  q.extend(round(sum(a[h::2])/6,3)for h in (0,1))
 assert q==([.271,.267,.347,.322] if j==3 else [.156,.143,.198,.194])
 print(j,q)
