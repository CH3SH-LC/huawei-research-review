# FollowTable: A Benchmark for Instruction-Following Table Retrieval
# https://arxiv.org/pdf/2605.00400v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S06.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='35c422e72726200f5041e92973f6f19fcac60a37f597327eb0590b2178e351ae'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7]}
def page(n):return text[n]
assert 'Huawei' in page(1)

s=page(7).replace('ta- ble','table')
parts=s.split('Table 4 presents')
assert len(parts)==3
x,y=[p.split('we can observe that')[0] for p in parts[1:]]
assert x==y and len(x)>80
print('Two identical introductions:',len(x),'characters between markers')

