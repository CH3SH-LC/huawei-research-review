# https://arxiv.org/pdf/2609.01068v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260901068.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c7d99427ed851628d94a44cb701ad802da2ec4f38fc2fbacdaa98498f9353769'
with fitz.open(pdf) as doc:
    assert len(doc)==17
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 6, 7, 12, 17]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260901068 PDF verified')
assert '0 ≤t < L' in p(4) and 'rt = L −t' in p(4) and 'at steps t ≥1' in p(4)
assert 't=0' in p(6) and '19,642' in p(12)
for n in (7,17):
 assert 'LMSYS 791.7 ± 536.1' in p(n) and 'LMSYS 578.8 ± 441.2' in p(n) and 'aggregated over decoding steps' in p(n)
for m,s in [(791.7,536.1),(791.75,536.15)]:
 a,b=(m+1+s*s/m)/2,(m+s*s/(m-1))/2
 print(a,b,(m+1)/2)
 assert s<m-1 and max(a,b)<577.91<578.75
