# Public author manuscript https://arxiv.org/pdf/2612.02990v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261202990.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dc7a7d9ea16321a52e24bd471ed2aef7a7e10eb9009765896f0c7cf3f2f023fb'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'Yihang Lou2, Xianjie Wu3' in p(1)
assert '1Huawei Technologies, 2Peking University, 2Beijing Information Science & Technology University' in p(1)
print(p(1).split('{')[0])
