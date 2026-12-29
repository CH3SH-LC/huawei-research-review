# Public author manuscript https://arxiv.org/pdf/2606.09141v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260609141.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='941814d43a6e6470e25c42b2ecc0a085710a33fc37db8a118491a4d635215810'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'each reported with 95% confidence intervals' in p(3)
t=p(3).split('modate the requirements')[0]
for row in ('0.721 0.00','0.702 0.08','0.711 0.15','0.695 0.05','0.714 0.12','0.668 -0.08'):assert row in t
print(t)
print([(n,t.count('CMOS'),t.count('confidence interval')) for n,t in enumerate(pages) if n])
