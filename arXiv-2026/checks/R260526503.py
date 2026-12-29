# Public author manuscript https://arxiv.org/pdf/2605.26503v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260526503.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a4a90b10da489a4fd6b88eedcc73ceeae413732ce55d511b5e25494de73dff3c'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(7)
assert 'best reported results (i.e., BEVBert [15])' in s and '3.94% in RGS and 3.31% in RGSPL' in s
assert '37.65±0.16 27.01±0.20' in s
for name,a,b in [('BEVBert [15]',3471,2444),('VER [17]',3371,2370),('3DGS-VLN [5]',3673,2674)]:
 assert f'{a/100:.2f} {b/100:.2f}' in s.split(name,1)[1][:94]
 print(name,'pp',(3765-a)/100,(2701-b)/100,'relative %',round((3765-a)*100/a,2),round((2701-b)*100/b,2))
