# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/debdbf60e8c45811886f7623b07e75df-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I003.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0d357dc721a85c973349e548e4b41ecbbb204aa2f9324bd1f441f9d6301c1550'
with fitz.open(pdf) as doc:
    assert len(doc)==38
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I003 PDF verified')
t=p(7).split('Table 1:')[1].split('Comparative evaluations')[0]
assert 'Training Testing Training Testing' in t
assert t.count('Average SEM Best run Average')==2
assert 'MLES 1.090 ±0.005 1.098 0.819 98.070 ±0.719 100.000 96.358' in t
assert 'average and best performance across five independent runs for both training and testing' in p(7)
print('Table 1 has two blocks of three training columns and one test column each. Check grouped headers on p7.')
