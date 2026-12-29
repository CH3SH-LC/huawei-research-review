from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A035.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='85d2d74624a83eef79dbda391ed811aa6e459b9b4f66ff1440d8fd45b7477163'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert '0.94s (2 steps × 2) latency with 9.0× and 6.5×' in p(1)
assert 'Ours 2 Steps×2 (0.84s)' in p(5) and '2 × 2 0.94' in p(5) and 'TRELLIS 25 × 2 6.1' in p(5)
assert 'Score Jacobian Chaining (SJC) (Song et al. 2020)' in p(2)
assert '2020. Score-based generative' in p(9) and '2020. Denoising diffusion implicit' in p(9)
assert round(6.1/.94,1)==6.5 and round(6.1/.84,1)==7.3
print(6.1/.94,6.1/.84)
