from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A069.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='66bbc8ebe9ffa9a7d69706f46927d41cdf7c303b83b638fb64e7cf9ff65c5366'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert '10.4%, 3.2%, and 7.2%' in p(1) and 'NeXT-8B by up to 5.8%' in p(2)
assert '43.9 58.4 – 531 87.1 43.1 72.8 1908 72.5' in p(4)
assert '54.3 65.6 79.0 556 88.4 48.9 79.5 2071 75.7' in p(4)
print([round(a-b,1) for a,b in [(54.3,43.9),(75.7,72.5),(65.6,58.4),(48.9,43.1)]])
