# Public author manuscript https://arxiv.org/pdf/2601.19213v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260119213.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e51c195a3e845155e86a44aad3caeae45ad79b01a6620525608c813798b0e61f'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'five benchmarks' in p(11) and 'Wino. BoolQ Avg.' in p(11)
r=list(map(float,p(11).split('LLaMA2-7B FP16 ')[1].split()[:7]))
assert abs(sum(r[:6])/6-r[6])<1e-6 and abs(sum(r[:5])/5-r[6])>1
print(r,sum(r[:5])/5,sum(r[:6])/6)
