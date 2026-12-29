# Public author manuscript https://arxiv.org/pdf/2603.08117v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260308117.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0520f568a4cdd30e766e5fd8f0a2ac5532a6c63d8f668d28ec8fe4af94403ece'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1) and '1Huawei Technologies Ltd.' in p(1)
assert 'The untrained model fails to invoke it altogether' in p(10)
with fitz.open(pdf) as d:
 xref=next(x[0] for x in d[9].get_images() if x[2:4]==(2370,3868))
 assert hashlib.sha256(d.extract_image(xref)['image']).hexdigest()=='4fbf4cc85a7f26eb435611be89b6b3c7240a79218321eb7a0b4c89f6242c1a01'
# Visual transcription. Inspect Figure 4 right, third group in both panels.
correct=[0,3.3,3.6]
incorrect=[1.4,4.8,13.0]
assert correct[0]==0<incorrect[0]
print('Zero-shot crawl',correct[0],incorrect[0],'sum of incorrect bars',1.9+.7+incorrect[0]+9)

# 补充核查 / Additional checks for the same PDF.
# Public author manuscript https://arxiv.org/pdf/2603.08117v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260308117.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0520f568a4cdd30e766e5fd8f0a2ac5532a6c63d8f668d28ec8fe4af94403ece'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1) and '1Huawei Technologies Ltd.' in p(1)

assert 'Each case (translated into English)' in p(17)
assert 'Failure to Interact with Webpage Elements' in p(19)
assert 'correct (gold root) website' in p(19) and 'exhibition hall map' in p(19)
s=p(20).split('F LIMITATIONS')[0]
assert s.count('Question')==1 and 'Honor of Kings' in s and '2025 KPL Spring Season' in s
assert 'Gold Root URL www.chnmuseum.cn' in s
assert 'Gold Specific Webpage https://www.chnmuseum.cn/cg/' in s
assert 'a map displaying the exhibition halls' in s
print('Museum example: question and gold URL checked')
