# Public author manuscript https://arxiv.org/pdf/2604.19406v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260419406.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1d199299954e642874635c6d68e556c24518c3af4ac8a48c1e82f7c989fe41a6'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

a=p(7)
assert 'consistently ranks first across all eight categories' in a
rows=[list(map(float,r[0].split())) for r in re.finditer(r'(?:\d\.\d+ ){10}',a)]
assert len(rows)==9 and [rows[j][7] for j in (5,7,8)]==[4.875,4.734,4.776]
ranks=[1+sum(x>c[-1] for x in c) for c in list(zip(*rows))[:8]]
assert ranks==[1]*7+[2] and rows[7][2]==rows[8][2]
print('HP-Edit ranks',ranks)
weights=[232,227,242,191,204,200,150,192]
assert sum(weights)==1638 and '1,638' in p(13)
for name,n in zip(['Add','Removal','Object Swap','Background Replace','Color','Bokeh','Relight','Stylize'],weights): assert f'{name} {n}' in p(13)
x=rows[2]
print('X2Edit',x[8],sum(x[:8])/8,sum(v*w for v,w in zip(x,weights))/1638)
assert 'Qwen- Image-Edit [17], FLUX.1-Kontext(Dev)' in p(6)
assert 'Qwen-Image-Edit[49]' in a and 'Kontext-Dev[17]' in a
for n,k,title in [(9,17,'Flux. 1 kontext'),(10,49,'Qwen-image technical report')]:
 s=p(n).split(f'[{k}]')[1][:294]
 assert title in s
 print(s)
