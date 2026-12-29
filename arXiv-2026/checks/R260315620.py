# Public author manuscript https://arxiv.org/pdf/2603.15620v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260315620.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a565cab8b0195a166686de774611095cf0f315c46cb411d18f32a83509ddaf02'
fitz.TOOLS.mupdf_display_errors(False)

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

from decimal import Decimal as D
assert 'Xuanyang Xi2' in p(1)
assert '9.63 26.17' in p(11)
s=(p(38)+' '+p(39)).split('Average')[1]
a=[D(x.split()[3]) for x in re.findall(r'(?:[0-9]+\.[0-9]{2} ){5}[0-9]+\.[0-9]{2}',s)]
# The first six numbers belong to the previous block's Average row.
a=a[-35:]
b=[D(x) for x in re.findall(r'\d+% \d+\.\d+ \d+% \d+\.\d+ \d+% (\d+\.\d+)',p(43))]
assert a==b and len(a)==35 and sum(a)==D('914.08')
assert '9.63 26.17' in p(39) and '9.63 26.12' in p(43)
assert sum(a)/35+D('.005')<D('26.165')
print(a,sum(a),sum(a)/35)

# 补充核查 / Additional checks for the same PDF.
# Public author manuscript https://arxiv.org/pdf/2603.15620v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260315620.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a565cab8b0195a166686de774611095cf0f315c46cb411d18f32a83509ddaf02'
fitz.TOOLS.mupdf_display_errors(False)

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'v ∼U(vmin, vmax)' in p(5)
assert 'N(0.8α, α/3)' in p(28) and 'clipped to [0.01, α]' in p(28)
assert 'direction angle θ is sampled uniformly' in p(28)
print(p(5).split('Level 1 (Predictable')[1][:192],p(28)[:290])
