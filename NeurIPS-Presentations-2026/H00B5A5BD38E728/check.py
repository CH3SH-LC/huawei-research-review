# Python 3.10+, no OCR. Compare transcribed cells against the original crops.
from pathlib import Path
import hashlib,sys
if not __debug__:raise RuntimeError('Run without -O')
d=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else d/'original.png'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='504ef69f2ac08e6b3037feca2a46bd0d2ff15c3e5c4f374a2d29d67fb6b1ede2'
from PIL import Image
with Image.open(src) as im:
 assert im.size==(2148, 1532)
 for j,box in enumerate([[442, 0, 1768, 210], [142, 716, 622, 862], [1641, 528, 2123, 716]],1):
  with Image.open(d/f'view-{j}.png') as crop:
   assert im.crop(box).convert('RGB').tobytes()==crop.convert('RGB').tobytes()
  print('Verified pixels',j,box)
for name,left,right in zip(['FastV','W-FastV','PDrop','VSCAN','IVC-Prune'],[3,34,40,42,28],[2,33,39,41,27]):
 assert left-right==1
 print(name,left,right,left-right)
