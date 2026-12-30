# https://arxiv.org/pdf/2603.26380v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260326380.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6f57b84d44765b128f70e170844064fc64d64cdec2ebe3bc4ae6f756dcafe4dc'
with fitz.open(pdf) as doc:
    assert len(doc)==21
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260326380 PDF verified')
s=p(7).split('Table 2:')[0]
def row(k):return list(map(F,s.split(k+' ')[1].split()[3:12]))
a,b,c,d=map(row,['SWA-ZS','FullAttn','SWA-CPT','SwiAttn'])
assert a[:8]==b[:8] and b[8]-a[8]==F('2.9')
avg=lambda x:sum(x[:8])/8
assert [avg(x)for x in [a,c,d]]==list(map(F,['53.425','53.75','53.7625']))
print(float(avg(d)-avg(a)),float(d[8]-a[8]))
