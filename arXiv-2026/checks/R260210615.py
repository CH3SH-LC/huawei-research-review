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
