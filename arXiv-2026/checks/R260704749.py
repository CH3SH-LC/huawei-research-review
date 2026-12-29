# https://arxiv.org/pdf/2607.04749v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260704749.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3e46e55db1dcf6241ffe9236d1d3a76b3926fc443d06d964a9a217461573f63a'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 9, 10]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260704749 PDF verified')
assert 'Huawei Technologies Co., Ltd.3' in p(1)
labels=['cost matrix','execution','build group','others']
assert 'into 5 parts:' in p(9) and all(f'{i}) {x}' in p(9)for i,x in enumerate(labels,1))
assert '1)2)4)' in p(9) and ' '.join(labels) in p(10) and 'Fig. 11. Time breakdown of ETC.' in p(10)
print('stated 5, listed and plotted',len(labels))
