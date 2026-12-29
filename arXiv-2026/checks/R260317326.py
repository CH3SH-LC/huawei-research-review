# Public author manuscript https://arxiv.org/pdf/2603.17326v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260317326.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3dca4f5602e5b2856fb6fb189244a9fa7cb9ab60bbb51bf31a3b2ab67cba978c'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'paired with Qwen3-1.7B' in p(10) and '11.31%' in p(10)
assert '18.52% on DocVQA and 13.68% on InfoVQA' in p(11)
for key,z in [('DocVQAtest',18.52),('InfoVQAtest',13.68)]:
 a,b,c,d=map(float,p(11).split(key+' ')[1].split()[:4])
 print(key,a-b,c-d,z)
 assert min(abs(a-b-z),abs(c-d-z))>.015
assert 'Average 70.07 58.76' in p(11) and round(70.07-58.76,2)==11.31
