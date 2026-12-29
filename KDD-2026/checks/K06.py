# KBest: Efficient Vector Search on Kunpeng CPU
# https://arxiv.org/pdf/2508.03016v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K06.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='742f662a006b2f6507533b22bde51ec0eca27362ce5f3303cd6b69549fc3af51'
with fitz.open(p) as pdf:
 assert len(pdf)==10
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 6, 7, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert all(x in page(7) for x in ('1.04x–1.34x','145 459 94 305 67 240 71 134','170 628 113 357 76 323 73 151','1.37x','1.03x'))
assert 'BigANN 100M' in page(6) and 'billion-scale BigANN' in page(8)
assert 627.5/459.5>1.36 and 73/71<1.04
print(628/459,73/71)

