from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A074.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f7ff7332e3fcd1651ed46b2eefdfc8c4070394703bab6f18b2031d4ca468b788'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'Ours w/o WT. 0.646 0.529 0.701 0.576' in p(5) and 'Ours 0.667 0.549 0.670 0.546' in p(5)
assert 'improves alignment across different judges and essay' in p(6)
assert '0.64=1.43' in p(6) and 'p denotes statistical significance' in p(6)
print(.670-.701,.546-.576,1.43>1)
