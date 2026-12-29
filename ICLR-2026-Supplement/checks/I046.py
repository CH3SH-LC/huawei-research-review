# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/065cb28127caf25d9f186f5460d7bb9c-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I046.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='cd9879161998113971eb4724c5bc34ea8ecad6b4b1891da856d8fb8508929478'
with fitz.open(pdf) as doc:
    assert len(doc)==24
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 14]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I046 PDF verified')
assert 'Selection Ranges Final Selction' in p(14)
assert 'Selction'=='Selection'[:3]+'Selection'[4:]
assert 'Fei Mi1, Yasheng Wang, Lifeng Shang1' in p(1)
print('p14 Selection / Selction. Inspect the superscripts on p1, with no affiliation inferred for the unmarked name.')
