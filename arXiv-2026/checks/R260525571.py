# Public author manuscript https://arxiv.org/pdf/2605.25571v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260525571.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5b9048ad714b972704bd16548308f3468d24e94d362864a7d72bdee57e5c86fb'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'state-of-the-art performance on challenging datasets such as MathVision and EMMA' in p(3)
assert 'MathVista MathVision' in p(10)
for s in ['Revisual-R1 [55] 73.1 48.8','AnE-1st 79.6 39.7','AnE-2nd 80.1 40.9','AnE-3rd 81.2 43.9']:
 assert s in p(10)
 print(s)
print((488-max(397,409,439))/10)
