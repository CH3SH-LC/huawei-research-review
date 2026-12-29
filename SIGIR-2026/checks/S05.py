# One Adapts to Any: Meta Reward Modeling for Personalized LLM Alignment
# https://arxiv.org/pdf/2601.18731v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S05.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2376f6ad4190570ab9785454b9db0180f47ad38d1fe962af93d3ec4519ea7929'
with fitz.open(p) as pdf:
 assert len(pdf)==18
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 8, 9]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'two equal groups' in page(8) and 'over all users' in page(8) and '20 random splits' in page(9)
for model,idx in [('BT [75]',0),('PAL [12]',3)]:
 vals=list(map(float,re.findall(r'(\d+\.\d) ±',page(9).split(model,1)[1])))[:9]
 x,y,t=vals[idx:idx+3]
 print(model,x,y,t,(x+y)/2)
 assert abs(t-(x+y)/2)>.10001

