# Public author manuscript https://arxiv.org/pdf/2602.10615v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260210615.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4487833c2b091d09370541cebae799d26c022d4615753999551d83583fafadec'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for n in (1,11,13):assert '9 hours to 5 minutes' in p(n)
assert 'achieving over 1000× speedup' in p(11)
assert 9*60/5==108 and 9.5*60/4.5<127
print(9*60/5,9.5*60/4.5,9*3600/1012)


assert '1024 GPUs, it occupies less than 100KB' in p(12)
with fitz.open(pdf)as f:
 obj=next(q for q in f[10].get_image_info(xrefs=True) if q['width']==1005 and q['height']==745 and 175<q['bbox'][0]<182)
 im=fitz.Pixmap(f,obj['xref'])
 # The 1024 tick is at x=925. Read the central vertical span of each marker.
 assert max(im.pixel(190,30))<90 and max(im.pixel(190,612))<90
 for name,rgb in [('GPT',(0,160,0)),('MoE',(0,128,255))]:
  marks=[y for y in range(31,612)if all(abs(u-v)<20 for u,v in zip(im.pixel(925,y),rgb))]
  y=(min(marks)+max(marks))/2
  kb=(612-y)*600/(612-30)
  print(name,y,kb)
  assert kb>350

