# Public author manuscript https://arxiv.org/pdf/2607.14989v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260714989.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='472dbf95cc98d3f976f1109dbc4f266991a2205c30c1fa7c1c5dcf88f3cf2246'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert all(x in p(13) for x in ['Gangtao Xin3','Guojie Zhu3','Hao Jiang3','Chong Chen3','3 Huawei Cloud Post-Training Team'])
for n in [8,22]:
 t=p(n).split('All values are averaged over tasks within each category except #Tasks.',1)[1]
 *w,total=map(int,t.split('Dataset Size #Tasks ',1)[1].split()[:5])
 assert sum(w)==total
 for name in ['Task length',' #Tools',' #Entity tables',' #Entities']:
  *scores,avg=map(float,t.split(name+' ',1)[1].split()[:5])
  value=sum(x*y for x,y in zip(scores,w))/total
  print(n,name,value,avg)
  assert (abs(value-avg)>.101)==(name!='Task length')
nums=list(map(float,re.findall(r'\d+\.\d{2}\b',p(9).split('Table 4')[0])))
assert len(nums)==220
for j in range(0,220,10):
 x=nums[j:j+10]
 assert abs((354*x[0]+60*x[2]+30*x[3]+200*x[4])/644-x[-1])<=.010001
print('22 leaderboard rows within tolerance')
