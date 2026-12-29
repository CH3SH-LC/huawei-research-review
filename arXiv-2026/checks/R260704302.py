# Public author manuscript https://arxiv.org/pdf/2607.04302v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260704302.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='144831cdc3288d21d98433e64632c77979ef6f3bbe79cac3ee1aa4d78e27ae14'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'recovers 37.5%' in p(1) and '1.12 pp to 0.70 pp' in p(1)
assert 'same configuration' in p(9) and 'smallest δw' in p(9)
assert all(s in p(11) for s in ['BF16 .714 .885 .704 .865','HiFA4 .706 .885 .725 .857','14,042','10,042','817','295'])
rows=[]
for name in ['BF16','Direct HIF4','RMS (used)','99th percentile']:
 cells=p(9).rsplit(name+' .',1)[1].split()
 cells[0]='.'+cells[0]
 rows.append([float(cells[i]) for i in [5,0,1,4]])
 print(name,rows[-1],cells[6:8])
bf,d,r,q=rows
def loss(x):return 100*sum(n*(a-b) for n,a,b in zip([14042,295,817,10042],bf,x))/25196
D,R,P=map(loss,[d,r,q])
print('Direct, RMS and percentile under full weights (pp)',D,R,P)
lo,hi=1-(R+.1)/(D-.1),1-(R-.1)/(D+.1)
print('recovery, interval',1-R/D,lo,hi)
assert D-.1>1.125 and round(R,2)==.70 and lo>.71 and hi<.80
c=[100*(.6*a+.4*b-z) for a,b,z in zip(bf,r,q)]
print('P - 0.4R',c)
assert max(c)+.1+.4*.705<.695
assert '9.72' in p(9) and '9.78' in p(9)
assert 'Outperforms either mechanism alone on every column' in p(13)
for s in ['11 5 50 11','13 7 87 29','5 4 52 12']:assert s in p(13)
assert 52>50 and 12>11
