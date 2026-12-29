# Public author manuscript https://arxiv.org/pdf/2606.07116v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260607116.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c8f8324a481a928278ecb3993b1b544970637a1d7e04810de982a62e2774a983'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Table 1 summarizes results across ten LLMs' in p(8)
headers=re.findall(r'Method ([\d.B -]+) PPL',p(7))
rows=re.findall(r'OffQ ((?:\d+\.\d+ ){12})',p(7))
assert len(headers)==len(rows)==2
for h,r in zip(headers,rows):
 assert len(h.split())==len(r.split())//2==6
 print(h)
assert 'DartQuant [7]' in p(5)
assert re.search(r'\[7\].{0,220}Quarot:',p(10))
assert re.search(r'\[60\].{0,220}Dartquant:',p(13))
print('12 models; [7] QuaRot, [60] DartQuant')
