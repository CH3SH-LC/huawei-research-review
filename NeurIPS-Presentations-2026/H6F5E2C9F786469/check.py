# Python 3.10+, no OCR. Compare transcribed cells against the original crops.
from pathlib import Path
import hashlib,sys
if not __debug__:raise RuntimeError('Run without -O')
d=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else d/'original.png'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='607fbe8ae02209d2117f196c14314dc916c8d873cd363f0032ab31c9ee2d441b'
from PIL import Image
with Image.open(src) as im:
 assert im.size==(4247, 2880)
 for j,box in enumerate([[122, 274, 3100, 451], [2903, 1418, 4115, 1817]],1):
  with Image.open(d/f'view-{j}.png') as crop:
   assert im.crop(box).convert('RGB').tobytes()==crop.convert('RGB').tobytes()
  print('Verified pixels',j,box)
rows=[[571, 391, 553, 579, 482, 515], [378, 242, 192, 431, 398, 391], [655, 397, 513, 543, 482, 518], [615, 380, 490, 500, 477, 492], [720, 398, 543, 533, 476, 534], [658, 400, 562, 529, 483, 526], [682, 405, 588, 586, 474, 546]]
def audit(rows,unit,idx,coef):
 # Rows end with the printed aggregate. Values are integers in the last printed place.
 for j,t in enumerate(rows):
  print(j+1, 'ordinary mean', sum(t[:-1])/(len(t)-1)/unit, 'printed',t[-1]/unit)
 # For common nonnegative normalized weights, each row's weighted residual
 # cannot exceed one last-place unit after rounding inputs and output.
 v=[sum(c*(rows[j][h]-rows[j][-1]) for j,c in zip(idx,coef)) for h in range(len(rows[0])-1)]
 bound=sum(map(abs,coef))
 print('combined residuals',v,'maximum under common weighting',bound)
 assert min(v)>bound

assert sum(rows[1][:-1])==1641
assert all(abs(sum(t[:-1])-5*t[-1])<=5 for j,t in enumerate(rows) if j!=1)
audit(rows,1000,[1,2,5],[-1,4,-4])
print('gap', (546-391)/1000,(sum(rows[-1][:-1])-1641)/5000)
