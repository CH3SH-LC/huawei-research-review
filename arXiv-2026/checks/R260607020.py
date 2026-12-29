# Public author manuscript https://arxiv.org/pdf/2606.07020v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260607020.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='36fb258870665a095a76ff006975c7ae6619d3dcfe7cc816c08634ef5719dbeb'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(17)
assert 'QT-idx = (MADE SCORE − BASELINE SCORE)/BASELINE SCORE divided by MADE TIME/BASELINE TIME' in s
assert 'MADE 8.02 7.26' in s
rows=re.findall(r'(\w+) (\d\.\d\d) (\d\.\d\d) (\d\.\d\d)',s)
assert len(rows)==7
for item,score,t,q in rows:
 score,t,q=map(float,(score,t,q))
 lo,x,hi=[((8.02+d)/(score-d)-1)*(t+d)/(7.26-d) for d in (-.005,0,.005)]
 print(item,q,lo,x,hi)
 if item=='genericagent':assert q==.20 and .30<lo<hi<.305
 else:assert round(x,2)==q
assert 'MADE 8.35 7.82 5.80 8.79' in p(15) and 'opencode 5.78 5.46 1.97 8.11' in p(15)
assert '+0.68' in p(15) and '+0.68' in p(6) and 'readability gap (+0.66)' in p(16)
assert 8.79-.005-(8.11+.005)>.665
