# Python 3.10+, no OCR. Compare transcribed cells against the original crops.
from pathlib import Path
import hashlib,sys
if not __debug__:raise RuntimeError('Run without -O')
d=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else d/'original.png'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='9741ddfd59b9dacb4eaee08916c212d6f5a0333ce7c01ed392996a57fc097ffe'
from PIL import Image
with Image.open(src) as im:
 assert im.size==(5120, 2810)
 for j,box in enumerate([[1280, 270, 3910, 588], [1080, 2300, 1815, 2775]],1):
  with Image.open(d/f'view-{j}.png') as crop:
   assert im.crop(box).convert('RGB').tobytes()==crop.convert('RGB').tobytes()
  print('Verified pixels',j,box)
# Units of 0.1 percentage point
groups=[[89,84,84,69,59],[127,68,54,44,15],[63,59,59,44,5]]
total=sum(map(sum,groups))
print([sum(g)/10 for g in groups],total/10,'gap in pp',(1000-total)/10)
assert total==923 and 2*(1000-total)>15
for g in groups:
 counts=[[n for n in range(206) if 2*abs(1000*n-v*205)<=205] for v in g]
 print('Equal-task hypothesis',counts)
 if g is groups[0]:assert counts==[[],[],[],[],[12]]
