from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A018.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0b5bf039f7fc91639398954bdff498e125676b2e62a8f07a10c97d45e5e0bb19'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'Across all evaluated models and benchmarks, our method consistently outperforms' in p(6)
assert '56.0 37.6 - 69.0 72.0 - 70.9 78.0 -' in p(6) and 'Ours 56.0 56.7 50% 68.2 79.5 50% 71.4 79.1 50%' in p(6)
assert '50% sparsity for all methods except Pretrained and LoRA' in p(6)
d=[round(x-y,1) for x,y in zip([56,56.7,68.2,79.5,71.4,79.1],[56,37.6,69,72,70.9,78])]
assert d==[0,19.1,-.8,7.5,.5,1.1]
print(d)
