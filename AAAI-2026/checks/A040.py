from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A040.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='eceb085808467f9173f86523dbd25cb57652b358975cd604642d7479418fb26c'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert all('89.3% and 91.7%' in p(n) for n in (1,2))
assert '5.2% of frames' in p(5) and '96.9%, 94.5%' in p(5)
for x,y in [(94.5,89.3),(96.9,91.7)]:
 assert round(x-5.2,1)==y
 print(x-5.2,100*(1-5.2/x),x*(1-y/100))
