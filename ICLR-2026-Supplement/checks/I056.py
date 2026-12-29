# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/d147f24cac1b6cd88753ca830e462bdc-Paper-Conference.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I056.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0ab17d1ee7e18baf03fe5f828b677f53c428a1a80c18d561984a69f47e917ce5'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1)
assert 'layers, heads, and token positions via mean pooling' in p(8)
assert 'across all heads, summing over selected token positions' in p(9)
assert 'Concatenate Sum over selected tokens Average' in p(15)
values=((1,3),(5,7))
joint=sum(map(sum,values))/4
separate=tuple(map(sum,values))
assert joint==4 and separate==(4,12)
print('Joint mean',joint,'per-head sum',separate)

# 补充核查 / Additional checks for the same PDF.
# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/d147f24cac1b6cd88753ca830e462bdc-Paper-Conference.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I056.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0ab17d1ee7e18baf03fe5f828b677f53c428a1a80c18d561984a69f47e917ce5'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]

assert 'Huawei' in p(1)
u,v,n=6,7,9

assert 's0, s1, . . . , sL' in p(5)
assert 'magnitude of their average' in p(u)
assert '1 L −1 L−1 X l=0 zl' in p(u)
assert 'flatten' in p(6) and 'RH·d' in p(6) and 'RH×d' in p(6)
assert 'value vectors at every layer' in p(v)
assert 'KV-CoE Value vectors from KV cache' in p(15)
H,d=2,3
assert 2*H*d!=H*d
z=[1+0j]*3
assert abs(sum(z)/(len(z)-1))==1.5 and abs(sum(z)/len(z))==1
assert 'Fast-thinking answer is correct and short' in p(n) and '≥128 tokens' in p(n)
assert 'Both fast and slow thinking are correct' in p(16) and 'Both are correct but require longer generation' in p(16)
assert 'Only slow thinking is correct' in p(16) and 'Neither is correct' in p(16)
fast_ok,slow_ok,length=True,False,100
assert fast_ok and length<128
assert not any([fast_ok and slow_ok,not fast_ok and slow_ok,not fast_ok and not slow_ok])
print('Entries',2*H*d,H*d,'Eq. 5',1.5,1,'Label example',fast_ok,slow_ok,length)
