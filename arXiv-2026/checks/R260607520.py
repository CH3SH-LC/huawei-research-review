# Public author manuscript https://arxiv.org/pdf/2606.07520v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260607520.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='bf6533f0e6cd0dcdc8136e53c122ae642c72f765f35e127ca243b58a2b634d87'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for n,c in [(7,'♣'),(12,'♠')]:
 assert c+'CFBench' in p(n) and '♣and ♠denote hard-only constraints and mixed constraints' in p(n)
 print(p(n)[:60])
assert 'CFBench (Zhang et al., 2025) 1,000 mixed / 25' in p(15)
