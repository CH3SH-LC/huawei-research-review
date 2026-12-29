# RoTE: Coarse-to-Fine Multi-Level Rotary Time Embedding for Sequential Recommendation
# https://arxiv.org/pdf/2604.13389v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S03.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='df218acbc9cd4053292e613e21bb086268ab935f1837b2fd052a583b8f6d64c1'
with fitz.open(p) as pdf:
 assert len(pdf)==5
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 3]}
def page(n):return text[n]
assert 'Huawei' in page(1)

counts=[(22363,12101,198360,.00073),(35598,18357,296175,.00045),(19412,11924,167526,.00073)]
for i,(u,t,c,val) in enumerate(counts):
 assert f'{u:,} {t:,} {c:,} {val:.5f}' in page(3)
 rho=c/(u*t)
 print(u,t,c,rho,val)
 assert (round(rho,5)==val)==(i!=2)
assert rho<.000725

