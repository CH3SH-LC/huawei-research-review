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


assert 'up to 1.91× speedup and 1.75× energy' in p(1)
assert 'up to 1.91× performance and 1.75× energy' in p(13)
assert 'on av- erage 1.91× speedup and 1.75× energy' in p(12)
assert 'Static Energy Speedup' in p(12) and 'Norm. Latency' in p(12)
with fitz.open(pdf)as f:
 words=f[11].get_text('words')
for lo,hi,want in [(419,428,[.74,.29,.75,.33]),(534,544,[.67,.35,.70,.40])]:
 q=[]
 for a,b in [(80,115),(117,148)]:
  q.extend(float(w[4]) for w in sorted(words) if lo<w[0]<hi and a<w[1]<b and re.fullmatch('0[.][0-9]{2}',w[4]))
 assert q==want
 print(q,q[0]/q[1],q[2]/q[3])
assert .735/.295>1.91 and .745/.335>1.75



assert 'MicroScopiQ [56]' in p(2) and 'MicroScopiQ [54]' in p(5)
assert 'MicroScopiQ:' in p(16).split('[54]')[1].split('[55]')[0]
assert 'OCP Microscaling Formats' in p(16).split('[56]')[1].split('[57]')[0]

