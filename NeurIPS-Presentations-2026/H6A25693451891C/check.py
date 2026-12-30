# Python 3.10+, no OCR. Compare transcribed cells against the original crops.
from pathlib import Path
import hashlib,sys
if not __debug__:raise RuntimeError('Run without -O')
d=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else d/'original.pdf'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='0271ca37954c21e158398fc96a0a0543b799df15e80703ecccc422b8d83a6611'
import fitz
assert hashlib.sha256((d/'reference.pdf').read_bytes()).hexdigest()=='15abf1a47b6075bc817062fa4000c5f8489a90267f1bde471c77aaae9501403b'
with fitz.open(src) as doc:
 assert len(doc)==8 and 'Huawei' in doc[0].get_text()
 text=' '.join(doc[5].get_text().split())
 assert text.count('Evaluation of camera pose estimation')==2 and 'Sintel' in text
 print(text)
with fitz.open(d/'reference.pdf') as doc:
 s=' '.join(doc[7].get_text().split()).split('Table 3:')[1]
 assert 'Evaluation of depth estimation on 7-Scenes, N-RGBD, and Sintel' in s
 assert '0.296 0.980 9.6s 0.013 0.994 14.7s 0.287 0.650' in s
 print(s[:590])
print('Compare the two embedded raster tables by eye using the following page and crop boxes', [[1, 18, 157, 947, 351], [6, 570, 77, 949, 220], [6, 5, 366, 591, 502], [8, 123, 187, 490, 280]])

