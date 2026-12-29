from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AX40732.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1dc5349124abbc983b6a8cb8b0ff22e6d8688868513ca333cc747f1a45984247'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert '0.65-point gain using just 5%' in p(2) and '12 benchmarks' in p(1) and '13 evaluation benchmarks' in p(6)
assert 'five pairwise comparison sets' in p(4) and '218, 252, 80, and 300' in p(4)
t=p(5).split('LLaMA2-7B FULL ')[1]
for row,expected in zip([t,t.split('RICO (1%) ')[1],t.split('RICO (5%) ')[1]],[462.49,470.32,462.60]):
 a=sum(map(float,row.split()[:12]))
 assert round(a,2)==expected
 print(a,a/12)
assert '39.19(+0.65)' in t and '38.55(+0.01)' in t
