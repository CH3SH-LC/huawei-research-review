# Python 3.10+, no OCR. Compare transcribed cells against the original crops.
from pathlib import Path
import hashlib,sys
if not __debug__:raise RuntimeError('Run without -O')
d=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else d/'original.png'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='40a92e0ef4f7a74af508f08d8717110bf9beae16ade1d9804599d35f3dafd66b'
from PIL import Image
with Image.open(src) as im:
 assert im.size==(4480, 2880)
 for j,box in enumerate([[1699, 298, 4020, 468], [1690, 656, 4400, 1336]],1):
  with Image.open(d/f'view-{j}.png') as crop:
   assert im.crop(box).convert('RGB').tobytes()==crop.convert('RGB').tobytes()
  print('Verified pixels',j,box)
rows=[[4813, 220, 1351, 5562, 241, 1666, 556, 3350, 2220], [4860, 2734, 631, 5955, 181, 3095, 2222, 5012, 3086], [7492, 9162, 3874, 8895, 2088, 5873, 3889, 7064, 6042], [7959, 8979, 4084, 9120, 3072, 7143, 5000, 7436, 6599], [8318, 9407, 5075, 9270, 2510, 5873, 5185, 7568, 6651], [8520, 9553, 5315, 9738, 3032, 6429, 5000, 7767, 6919], [8380, 9431, 5916, 9476, 3133, 7302, 5370, 8114, 7140], [8037, 9560, 6156, 9794, 3213, 6905, 5556, 7899, 7140], [7617, 8220, 270, 9326, 602, 2143, 1111, 6303, 3681], [8738, 9890, 7027, 9775, 2289, 5952, 3333, 7816, 6007], [7850, 8230, 4144, 8954, 602, 4286, 3889, 7022, 5622], [8411, 7761, 3333, 8947, 2229, 3095, 3333, 9132, 5780], [8551, 9505, 4414, 9551, 3735, 4524, 5000, 8337, 6702], [8528, 9165, 7612, 9325, 1687, 6786, 4166, 8499, 6971]]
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

assert sum(rows[8][:-1])==35592 and sum(rows[9][:-1])==54820
assert all(abs(sum(t[:-1])-8*t[-1])<8 for j,t in enumerate(rows) if j not in (8,9))
audit(rows,100,[8,3,12],[3,-2,-3])
audit(rows,100,[9,5,13],[5,-2,-4])
print('PEARL vs 32B', (6971-6007)/100,(6971*8-54820)/800)
