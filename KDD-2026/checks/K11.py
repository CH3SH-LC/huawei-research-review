# When Hard Negatives Hurt: Bridging the Generative-Discriminative Gap in Hard Negative Synthesis for Retrieval
# https://arxiv.org/pdf/2606.01304v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K11.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='035a7c744296bb61335fe71538ce4709c5ae34e79c7f6d6c69f9f57cd6c3c339'
with fitz.open(p) as pdf:
 assert len(pdf)==15
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 13, 14]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '0.1 (59.02)' in page(13)
assert all(x in page(14) for x in ('Entropy loss weight 𝜆 0.05','𝜆= 0.1) are selected','57.92 58.14 59.02 57.69'))
print('Difference',round(59.02-58.14,2))

