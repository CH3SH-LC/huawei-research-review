# https://arxiv.org/pdf/2609.35257v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260935257.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a44551a27a434373026fdc1cfba2ecfe80d5639cc1f9e104794adb88d3def21d'
with fitz.open(pdf) as doc:
    assert len(doc)==34
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 9, 27, 32, 33]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260935257 PDF verified')
import csv,statistics,itertools
assert 'All fine-tuning methods use BF16' in p(8) and 'OPT-30B' in p(9)
assert 'official RTE accuracy on 277 examples' in p(27)
assert 'Trained methods use three seeds' in p(32)
assert 'Table 29:' in p(33) and 'sample standard deviations' in p(33)
root=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources'/'R260935257'
folder=root/'results/main/qwen3-0.6b'
def load(path,sha):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha,path
    return path.read_text('utf-8-sig').splitlines()
runs=list(csv.DictReader(load(folder/'official-by-seed.csv','97dd24af01ef0df783ec779351a13b88892f101e28b3f64940f292a67b8265e5')))
summary=list(csv.DictReader(load(folder/'paper-main.csv','919f41ab566ef35198516f3eb7bb14d2aa8062b938335d88f668e127ed526f2c')))
config=load(root/'configs/main/experiments.yaml','bfd35ca0ddd0a5d77e73b5a5f60cf913b73edb166350fcb203a1a8991230fab7')
assert config[695]=='- id: opt30-mezo' and config[711].strip()=='dtype: float16'
def stats(v):return statistics.mean(v),statistics.stdev(v)
def displayed(v):return '±'.join(f'{x:.2f}'for x in stats(v))
for method in ('MeZO','AIM-ZO'):
    row=p(33).split(method+' ',1)[1].split()[:6]
    for task,cell in zip(['RTE','BoolQ','SST-2','WiC','MultiRC','SQuAD'],row,strict=True):
        metric={'MultiRC':'answer_accuracy','SQuAD':'f1'}.get(task,'accuracy')
        def matches(r):return (r['method'],r['dataset'],r['metric'])==(method,task,metric)
        records=list(filter(matches,runs))
        ref,=filter(matches,summary)
        n=3 if task in ('BoolQ','SQuAD') else 5
        assert len(records)==int(ref['num_seeds'])==n
        assert sorted(int(t['seed'])for t in records)==[42,142,242,342,442][:n]
        vals=[100*float(t['value'])for t in records]
        assert all(abs(a-100*float(ref[b]))<1e-8 for a,b in zip(stats(vals),('mean','sample_std')))
        assert displayed(vals)==cell
        if n==5:
            triples=list(itertools.combinations(vals,3))
            assert len(triples)==10 and not any(displayed(x)==cell for x in triples)
        print(method,task,n,cell)
        if task=='RTE' and method=='AIM-ZO':
            assert [round(y*277/100)for y in vals]==[215,211,218,215,216]
assert [a for a in range(832) if F('77.615')<=F(100*a,831)<=F('77.625')]==[645]
# The sum of squared integer deviations equals their sum modulo 2.
lo,hi=[(F(x)*277/100)**2 for x in ('0.915','0.925')]
assert 6<lo<hi<7
print('RTE three-run variance interval',float(lo),float(hi),'contains no integer.')
