# https://arxiv.org/pdf/2604.01707v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401707.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9a91790774b65333b8540e3354923a5d3ca981b7dcae27b01d1853c8dccf1097'
with fitz.open(pdf) as doc:
    assert len(doc)==24
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 9, 18]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260401707 PDF verified')
import re
assert 'Accuracy is assessed' in p(7) and 'Open-domain knowledge' in p(18)
s=p(9).split('Qwen3.5-27B')[0].split('MemTree ')[1].split('MemoryOS')[0]
cols=list(map(F,re.findall(r'\d+\.\d+',s)))
assert len(cols)==15
*classes,overall=cols[2::3]
assert overall-max(classes)==F('.93')>F('.01')
print('Group maximum, overall:',float(max(classes)),float(overall))
