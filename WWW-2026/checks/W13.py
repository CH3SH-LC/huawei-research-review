# To Search or Not to Search: Aligning the Decision Boundary of Deep Search Agents via Causal Intervention
# https://arxiv.org/pdf/2602.03304v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W13.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='953448c3eaa927ca13dadf597458fd69b4a2498e3a05ceaff38626f2ac0babbf'
with fitz.open(p) as pdf:
 assert len(pdf)==11
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5, 6]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert all(s in page(5) for s in ['0.190 to 0.410','0.672 to 0.505','0.196 to 0.263'])
assert '0.174 269.77 1.142 0.1265 0.7651' in page(6) and '0.381 464.02 2.014 0.3280 0.5210' in page(6)
for x,y,m,n in [(.174,.381,.190,.410),(.7651,.521,.672,.505),(.1265,.328,.196,.263)]:
 print(round(y-x,4),round(n-m,4))
 assert (y-x)*(n-m)>0 and abs((y-x)-(n-m))>.002
assert 2.014/1.142>1.6

