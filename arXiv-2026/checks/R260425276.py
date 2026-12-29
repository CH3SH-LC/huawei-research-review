# Public author manuscript https://arxiv.org/pdf/2604.25276v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260425276.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d226786f247df6e2276907ba9f8c85285a1156c58cfc4cae80ab6bd1ad7a52c1'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

a=p(7).split('Table 3.')[0]
assert 'TVGBench [32]' in a and '47.3 54.5 37.6 19.7' in a and '41.8 29.4 16.4' in a and '37.0 25.5 14.6' in a
assert '52.8% on R1@0.3' in p(8) and 'Time-R1 (41.8%) and TRACE (37.0%)' in p(8)
print('pp',(528-418)/10,(545-418)/10)
