# https://arxiv.org/pdf/2607.08529v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260708529.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='02c835b806cca8a6d8debf8eb0b85777940a0e06fd082ea698858084004e614d'
with fitz.open(pdf) as doc:
    assert len(doc)==8
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 5]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260708529 PDF verified')
import re,statistics
assert 'Huawei Ireland Research Centre' in p(1)
assert 'majority of runs for six log spaces' in p(4)
assert 'Pass = rank 1 in majority of runs' in p(5)
def parts(n,k,minimum=1):
    if k==1:
        if n>=minimum:yield [n]
        return
    for x in range(minimum,n//k+1):
        for tail in parts(n-x,k-1,x):yield [x]+tail
rows=re.findall(r'space_(\d+) (\w+) ([.\d]+) ± ([.\d]+) ([.\d]+)†? (\d+)',p(5))
assert len(rows)==11
bad=[];passes=0;tot=0;miss=0
for key,status,mrr,sd,avg,z in rows:
    k=10-int(z)
    miss+=int(z)
    options=[]
    for n in range(math.ceil(k*(F(avg)-F(1,200))),math.floor(k*(F(avg)+F(1,200)))+1):
        for v in parts(n,k):
            scores=[F(1,t)for t in v]+[F(0)]*int(z)
            if abs(sum(scores)/10-F(mrr))<=F(1,2000):options.append((v,scores))
    assert len(options)==1
    v,scores=options[0]
    assert abs(statistics.stdev(scores)-float(sd))<.000501
    tot+=sum(scores)
    passes+=v.count(1)>5
    if (v.count(1)>5)!=(status=='Pass'):bad.append(key)
    print(key,status,v)
assert passes==9 and bad==['03','04','06'] and miss==4 and round(float(tot/110),3)==.790
print('first-rank majority',passes,'macro MRR',float(tot/110))
