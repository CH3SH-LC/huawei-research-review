# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/92f6e26483236ba4993c72c20712a37c-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I108.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='cf0cf8631431273549393e726cd4917fbd2763e4a25e89efda0c5aa7c10f6beb'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 5, 6]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I108 PDF verified')
assert 'reference frame Iref and N input multi-view source images' in p(4)
assert 'a sequence of N multi-view frames' in p(4) and 'remaining frames' in p(4)
assert '(2)' in p(5) and 'ref = 0' in p(6) and 'remaining corrected frames' in p(6)
sources=(1,2,3)
frames=(0,)+sources
assert len(frames)==4 and len(sources)==3
print('Figure 3 example. Figure 2 caption N =',len(sources),'Section 3.2 N =',len(frames))
