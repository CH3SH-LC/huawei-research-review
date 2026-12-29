# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260935257.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'a44551a27a434373026fdc1cfba2ecfe80d5639cc1f9e104794adb88d3def21d', 'PDF version mismatch'
print('R260935257', 'PDF SHA-256 OK')
# pp. 27,32,33, Table 29. Data in links at commit 9983bfefcea06892d46e7bf9a9520a95a3c577e1.
# Optional second CLI argument: path to a local checkout of that revision for extra file checks.
import csv, statistics
seeds=[42,142,242,342,442]
counts=[215,211,218,215,216]
n=277
scores=[100*x/n for x in counts]
mu,sd=statistics.mean(scores),statistics.stdev(scores)
assert (round(mu,2),round(sd,2))==(77.62,.92)
print('five seeds',mu,sd)
possible=[x for x in range(3*n+1) if F('77.615')<=F(100*x,3*n)<=F('77.625')]
assert possible==[645]
# Sum d_i^2 is even since d_i^2 = d_i mod 2 and sum d_i = 0.
lo,hi=[(F(x)*n/100)**2 for x in ('0.915','0.925')]
assert 6 < lo < hi < 7
print('three seeds require integer variance in',float(lo),float(hi),'impossible')
if True:
    root=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources'/'R260935257'
    folder=root/'results/main/qwen3-0.6b'
    def load(path,sha):
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha, path
        return path.read_text('utf-8-sig').splitlines()
    def rows(name,sha):
        return [r for r in csv.DictReader(load(folder/name,sha))
                if r['method']=='AIM-ZO' and r['dataset']=='RTE' and r['metric']=='accuracy']
    vals=rows('official-by-seed.csv','97dd24af01ef0df783ec779351a13b88892f101e28b3f64940f292a67b8265e5')
    assert [int(r['seed']) for r in vals]==seeds
    assert all(int(r['num_examples'])==n and abs(n*float(r['value'])-v)<1e-8 for r,v in zip(vals,counts))
    summary,=rows('paper-main.csv','919f41ab566ef35198516f3eb7bb14d2aa8062b938335d88f668e127ed526f2c')
    assert int(summary['num_seeds'])==5
    assert abs(float(summary['mean'])*100-mu)<1e-8 and abs(float(summary['sample_std'])*100-sd)<1e-8
    config=load(root/'configs/main/experiments.yaml','bfd35ca0ddd0a5d77e73b5a5f60cf913b73edb166350fcb203a1a8991230fab7')
    assert config[695]=='- id: opt30-mezo' and config[711].strip()=='dtype: float16'
    print('逐种子数据与配置校验通过 / Linked CSV and configuration hashes and fields verified')
