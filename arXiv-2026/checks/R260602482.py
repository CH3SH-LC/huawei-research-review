# Public author manuscript https://arxiv.org/pdf/2606.02482v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260602482.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e4f06b7df7474285a06f03ddc06da9396a13b4fdb13b5576792d534e5f559a91'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from decimal import Decimal as D
a,b=p(22).split('Table B9:')
raw=list(map(int,re.findall(r' (\d+) (?:30|60|24|1|10) (?=[A-Za-z])',a)))
pairs=re.findall(r' (\d+) (\d+\.\d\d) (\d+\.\d\d)(?= |$)',b)
assert 'Total Multi-Stream - - 857' in a and len(raw)==16 and sum(raw)==877
assert len(pairs)==18 and pairs[-1]==('451','70.90','160.30')
sums=[sum(map(D,c)) for c in zip(*pairs[:-1])]
assert sums==[454,D('70.85'),D('160.09')]
bound=D('.005')*len(pairs)
assert D('70.90')-sums[1]<bound<D('160.30')-sums[2]
print(raw,sum(raw),pairs,sums,bound)
