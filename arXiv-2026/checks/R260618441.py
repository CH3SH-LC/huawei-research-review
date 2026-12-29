# Public author manuscript https://arxiv.org/pdf/2606.18441v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260618441.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7fc59a8499e99c6e8a69cc3842dbe5440f5ea2d13880c6a4569a5f83efb49571'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Figure 3: Multi-source consensus' in p(4)
assert 'wi = wbase' in p(5) and 'P(i) = wi' in p(5)
assert 'wbase = 0.1' in p(7)
# Manual transcription from Figure 3(a3), (b1) and (b4), page 4.
scene={5,10,11,14,15}
semantic={7,8,11,15}
w={j:1+10*(j in scene)+30*(j in semantic) for j in range(1,17)}
assert sum(w.values())==186
for j,v in [(1,.02),(5,.08),(15,.15)]:
 q=w[j]/sum(w.values())
 assert abs(q-v)>.005
 print(j,q,v)
