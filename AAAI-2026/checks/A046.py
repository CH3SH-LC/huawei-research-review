from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A046.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='312790a16e2a34c30d671db70e0c4872f5e37e92f23f5d801d4de97f0566233f'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'Avg acc column is the mean' in p(6)
for key in ['SpQR 3.98','VPTQ 4.01','VPTQ 3.01','PocketLLM (ours) 3.02']:
 x=list(map(float,p(6).split(key+' ')[1].split()[:6]))
 d=sum(x[:5])/5-x[5]
 assert abs(d)>.01
 print(key,x,sum(x[:5])/5,d)
assert 'PiQA (Tata and Patel 2003)' in p(5) and 'PiQA: An algebra for query- ing protein data sets' in p(9)
