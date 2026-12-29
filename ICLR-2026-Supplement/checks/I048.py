# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/052483e6d5097f8d1892f04bfc90da41-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I048.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='191db783e1ac7131bf606f95d7848c88d7a4fdf2d0cbf7940e2e3f00de903f4e'
with fitz.open(pdf) as doc:
    assert len(doc)==42
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 30, 33, 42]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I048 PDF verified')
assert 'R1-TAMP' in p(30) and 'Experiment Ours o1-TAMP o1-TAMP' in p(30)
for row in ('39.22 211.40','92.83 337.10','167.82 353.88','82.47 305.07'):
    assert row in p(30)
assert 'As shown in Table 8' in p(42)
assert 'Table 8:' in p(33) and 'Time limit = 25 s' in p(33)
assert all(v in p(42).split('Table 19:')[1] for v in ('GPT-4o','Qwen3-4B','Qwen3-8B'))
print('p30 duplicate header. p42 names Table 8, but all three backbones appear in Table 19.')
