# Public author manuscript https://arxiv.org/pdf/2610.11573v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261011573.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='78a7fb769de238554816a186da39809b15fe8165ccbd5065bd8ed80dc9f90ea8'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'consistently achieves the highest recall scores at ranks 1, 3, and 5' in p(24)
blocks=p(25).split('Table 8:')[0].split('Base Retriever: ')[1:]
assert len(blocks)==3
exceptions=[]
for block in blocks:
 rows=re.findall(r'(HyDE|Mill|Query2Doc|SeCom|A-Mem|MemoryOS|Ours) ((?:\d+\.\d\d ){8}\d+\.\d\d)',block)
 assert len(rows)==7 and rows[-1][0]=='Ours'
 for j,col in enumerate(zip(*(map(float,row.split()) for _,row in rows))):
  if col[-1]<=max(col[:-1]):exceptions.append((block.split()[0],j,rows[col.index(max(col))][0],round(col[-1]-max(col[:-1]),2)))
assert exceptions==[('MPNet',4,'A-Mem',-.20),('MPNet',5,'A-Mem',-.50)]
print('27 columns, exceptions:',exceptions)
assert 'on three datasets' in p(26) and 'across all four datasets' in p(26)
print('Table 9 blocks',re.findall(r'(\S+) w/o Prun \d+',p(26)))
