# Public author manuscript https://arxiv.org/pdf/2603.18599v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260318599.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d99db77f78432a953e141822b586cd47afecff3f23ffe73d09ddca7f21634e0b'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

s=p(9)
for marker in ['[11] Yaron Leviathan','21184– 21195','Serge Belongie, Ja Hays','[18] Aditya Rah','8821–8831']:
 assert marker in s,marker
print('Compare with the linked records manually')
print('[11] Yaniv Leviathan, pp. 19274-19286 https://proceedings.mlr.press/v202/leviathan23a.html')
print('[13] James Hays https://www.microsoft.com/en-us/research/publication/microsoft-coco-common-objects-in-context/')
print('[18] Aditya Ramesh https://proceedings.mlr.press/v139/ramesh21a.html')
