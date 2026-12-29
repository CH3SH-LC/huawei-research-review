# https://arxiv.org/pdf/2604.19494v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260419494.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e4813886c1b8a0bb8e0a7109ce2ff8a1cb2d88b84600fa2c318966406c161495'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 12, 13]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260419494 PDF verified')
for j in [1,3,13]:assert '12.4×' in p(j)
assert '12.4×, 16.2×, and 15.2×' in p(12)
assert 'does not decrease when adding more nodes' in p(12)
assert '11.9x 12.4x 9.5x 9.5x' in p(12)
assert max(12.4,16.2,15.2)>12.4 and 9.5<11.9<12.4
print('Max 16.2, DeepSeek DPC drop %',100*(1-9.5/12.4))
