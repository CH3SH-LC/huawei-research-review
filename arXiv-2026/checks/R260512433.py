# Public author manuscript https://arxiv.org/pdf/2605.12433v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260512433.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='07fdcb62f87f4d85d6e2c64b568b1e1c5dd540b559c0613c960caaa6e8febcc5'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'For the EPI L1i prefetcher' in p(11) and '37.2% to 28.0%' in p(11)
with fitz.open(pdf) as doc:
 shapes=doc[10].get_drawings()
 bars=sorted([(r.x0,r.height) for q in shapes if q['fill'] and (r:=q['rect']).x0>336 and abs(r.y1-184.747)<.02 and 9<r.width<11 and r.height>1])
 grids=[r for q in shapes if q['fill'] and (r:=q['rect']).x0>336 and abs(r.y1-184.747)<.02 and 72<r.width<73 and 42<r.height<44]
assert len(bars)==18 and len(grids)==3
values=[40*h/grids[0].height for x,h in bars]
for i,name in enumerate(['EPI','Barca','FNL+MMA']):print(name,values[i*6],values[i*6+5])
assert values[0]<34.2 and values[5]<25 and abs(values[12]-37.2)<.2 and abs(values[17]-28)<.2
