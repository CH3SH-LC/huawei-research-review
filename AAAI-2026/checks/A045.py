from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A045.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7e6f1ccfacbc8abf1f303eb1acfda74fbdef13b489ce75fc85a08bfd3ab808e9'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'outperforms other approaches across all three metrics' in p(5)
t=p(6).split('Dλ↓')[-1].split('Table 2:')[0]
r=list(map(float,re.findall(r'0\.\d{4}',t)))
assert len(r)==39
for j,s in enumerate([-1,-1,1]):
 a=r[13*j:13*j+13]
 rank=1+sum(x*s>a[-1]*s for x in a)
 assert rank==[2,3,3][j]
 print(rank,max(a,key=lambda x:x*s))
assert all(x in p(6) for x in ('0.9902','0.9906','2.8950','2.8910'))
assert '0.3684' in p(7) and '0.2432' in p(7)
