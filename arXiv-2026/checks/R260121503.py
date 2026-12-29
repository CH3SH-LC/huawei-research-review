# Public author manuscript https://arxiv.org/pdf/2601.21503v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260121503.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1432622c31fa3d80a6e62b9f5c0856b0033ab327a9b0d6267bb131afaa708879'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from decimal import Decimal as D
assert '57.93% across six tasks' in p(3) and '5.45 percentage point' in p(3)
vals=list(map(D,p(4).split('Ours 1.4B yes ')[1].split()[:7]))
assert sum(vals[:6])==D('347.55') and vals[6]==D('57.20')
assert sum(vals[:6])/6-D('.005')>vals[6]+D('.005')
print(vals,sum(vals[:6])/6)


assert 'L2(hj, hk) = ||PreNorm(hj) −PreNorm(hs)||2' in p(3)
assert 'hj and hk denote the input features' in p(3)
assert 'Reserve KL and PN loss denote the re- verse KL' in p(4)
print('Eq 6 and Table 2 checked')

