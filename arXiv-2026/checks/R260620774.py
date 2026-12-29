# Public author manuscript https://arxiv.org/pdf/2606.20774v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260620774.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='078a9daf564e59a4720810dde94c005175fbddb380337839e599a80b58fbb7f0'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for t in ('CamCloneMaster [24] Video','ReCamMaster [15] Pose','CamCloneMaster [15] Video'):assert t in p(9)
for a,b in [('15. Jianhong Bai','Recammaster:'),('24. Yawen Luo','Camclonemaster:')]:
 s=p(16).split(a)[1][:189]
 assert b in s
 print(a,s)
