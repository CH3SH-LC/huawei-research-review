# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260319575.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'd6d22aca934b87923d32967a6d703abcdd9bef86dd4b3d8054a7d33a70039658', 'PDF version mismatch'
print('R260319575', 'PDF SHA-256 OK')

def paper(p):return 2*p/(1+p*p)-1
def released(p):return 1-(2*p+1)/(p+2)
for p in (F(1,5),F(4,5)):
 print(p,float(paper(p)),float(released(p)))
 assert -paper(p)!=released(p)
for i in range(1,99):
 x,y=F(i,100),F(i+1,100)
 assert paper(x)<paper(y) and released(x)>released(y)
# Table 4, DeepLabV3 R50 and R101 then Mask2Former R50, VOC followed by COCO.
diffusion=[616,648,602,324,342,310]
magic=[629,653,593,326,340,305]
delta=[a-b for a,b in zip(magic,diffusion)]
print('mIoU differences in points',[d/10 for d in delta])
assert sum(d>0 for d in delta)==sum(d<0 for d in delta)==3

import json
evidence=Path(__file__).resolve().parents[1]/'sources'/'R260319575'/'lines.json'
assert hashlib.sha256(evidence.read_bytes()).hexdigest()=='715a1b2f7c7cf004563357329373cab7a86dd8bdad19304f03168e374c162163'
src=json.loads(evidence.read_text(encoding='utf8'))
assert src['ref']=='6d850aded3666e34e57ed7dce52cf6400bd75144' and all(src['ref'] in r['url'] for r in src['files'])
for hit in src['files']: print(hit['url'],sorted(map(int, hit['lines'])))
