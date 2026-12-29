# From Evidence to Trajectory: Abductive Reasoning Path Synthesis for Retrieval-Augmented Generation Agents Development
# https://arxiv.org/pdf/2509.23071v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K18.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='67b275aedc3ca07e3d1fa544815893549bc981d1ddb86d40bafc6234843d146b'
with fitz.open(p) as pdf:
 assert len(pdf)==16
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 4, 6, 7, 8, 13]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'former Indian tennis player' in page(4) and '1987' in page(4) and 'Naresh Kumar (tennis), date of birth, 22 December 1928' in page(13)
assert 1928<1954<1987
assert 'substantially surpass all baseline models' in page(7)
assert '77.6 84.2' in page(6) and '76.7 79.0' in page(6)
assert all('53.8 66.4 44.3 54.6 91.3 93.6 '+x in page(8) for x in ('63.1 71.5','62.8 71.3'))
print('Check cross and tick in Figure 3 visually. EM/F1:',(53.8+44.3+91.3)/3,(66.4+54.6+93.6)/3)

