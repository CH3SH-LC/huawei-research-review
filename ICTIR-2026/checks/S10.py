# RAMP: Robust Ad Recommendation Under Limited Personalized-Feature Availability via Masking and Alignment Pathways
# https://arxiv.org/pdf/2607.17473v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S10.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='08753577f8ec5b73065abedc586baba93e1bc4874c093afca54c48e3de568991'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'same backbone' in page(7) and 'PNN for TaobaoAd/CriteoPrivateAd' in page(7)
assert 'PP 0.3911 75.82 0.1968 59.33 0.4098 79.03' in page(7)
for row in ['PP-PNN 0.1968 59.33 0.4087 78.77','PP-FCN 0.1972 58.94 0.4098 79.03','RAMP-PNN 0.1968 59.39 0.4035 79.52']:assert row in page(8)
assert '0.4035* 79.52*' in page(7)
assert round(79.52-79.03,2)==.49 and round(79.52-78.77,2)==.75
print(.49,.75)

