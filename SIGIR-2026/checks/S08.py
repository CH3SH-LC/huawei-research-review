# Modular Representation Compression: Adapting LLMs for Efficient and Effective Recommendations
# https://arxiv.org/pdf/2604.18146v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S08.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d08f221f625a0157f51bb87fce6e971d6f1aa67a171b25c0db0fc6440b76cac4'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5, 6, 7]}
def page(n):return text[n]
assert 'Huawei' in page(1)

import unicodedata
def plain(n):return ''.join(unicodedata.normalize('NFKC',page(n)).split())
assert 'LHSIC=HSIC' in plain(5) and 'L=Lmatch+αLHSIC' in plain(6)
assert '0.01 to balance' in page(7) and '0.89%' in page(7)
def mul(x,y):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*y)] for r in x]
def hsic(a,b):
 j=[[.5,-.5],[-.5,.5]]
 g=lambda x:[[1,x],[x,1]]
 z=mul(mul(g(a),j),mul(g(b),j))
 return z[0][0]+z[1][1]
u,v=hsic(.5,.8),hsic(.5,.6)
assert math.isclose(.01*(v-u),.001)
assert 'MRL 128 0.7943' in page(7) and 'MARC-C 128 0.8011' in page(7)
assert 100*(.80115/.79425-1)<.87
print(u,v,.01*(v-u),100*(.8011/.7943-1))

