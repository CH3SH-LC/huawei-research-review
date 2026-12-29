# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/5bcb807ae43ad0851a6ba6162a866404-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I051.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3c332c42e882417f4d5efb72e48803a772fe7ea9aa9137255d65bdd7b7983737'
with fitz.open(pdf) as doc:
    assert len(doc)==25
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 14, 20]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I051 PDF verified')
assert 'Method Sparsity Total' in p(7) and 'ASA G 0.82 0.569' in p(7)
assert 'Sparsity (%) VBench-2.0 ASA 0.8 0.539 ASA G 0.82 0.569 ASA G w/o AM 0.82' in p(14)
assert all(v in p(20) for v in ['τ =0.8','440 ms','88 ms'])
fraction=F('0.8')
assert 440*(1-fraction)==88 and 440*(1-fraction/100)==F('436.48')
print('Fraction convention gives 88 ms. Percent convention gives 436.48 ms.')
