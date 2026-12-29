# Public author manuscript https://arxiv.org/pdf/2606.20650v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260620650.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='06a2562eb3fca1af058bee0b622d52aa83c651d41a3700024e2e3930ec4b608d'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

a,b=p(4).split('Table 4:',1)
assert 'Female' in a and 'Male' in a
s=b.split('0.0486')[0]
assert 'within each speaker' in s and 'Model ECS ↑ WER ↓' in s and 'Female' not in s and 'Male' not in s
print(s)
