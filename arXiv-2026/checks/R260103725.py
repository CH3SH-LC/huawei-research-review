# Public author manuscript https://arxiv.org/pdf/2601.03725v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260103725.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f10687d8540a24449c1ec1728ed49ffccfa410af3803c328213cb504a7b783b3'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Wireless (RLFT)' in p(7) and 'Datacom (RLFT)' in p(7)
assert '38.7 (B)' in p(7) and '47.0 (C)' in p(7)
assert '46.96%' in p(7) and '38.70% across both domains' in p(8)
assert round(46.96,1)==47.0
print('Datacom minus Wireless in points',round(46.96-38.70,2))

# 补充核查 / Additional checks for the same PDF.
# Public author manuscript https://arxiv.org/pdf/2601.03725v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260103725.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f10687d8540a24449c1ec1728ed49ffccfa410af3803c328213cb504a7b783b3'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]

assert 'Huawei' in p(1)
for n in (3,4):
 x='Answer the following question concisely within three reasoning steps'
 assert x in p(n)
 print(n,x)
assert 'we use a QAP' in p(4)
x=p(16).split('Prompts for quick answer:')[1].split('Problems:')[0]
assert 'no more than three sentences' in x and 'minimize the reasoning process' in x
print(16,x)
