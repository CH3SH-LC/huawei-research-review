# https://arxiv.org/pdf/2606.19939v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260619939.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4fde98353bf8aaca2e915ef3b1af5ff3e1d3e4f57e77177ea3f5a1baf146aef6'
with fitz.open(pdf) as doc:
    assert len(doc)==22
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 18, 19]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260619939 PDF verified')
assert 'complete MathWriting test set containing 7,644 samples' in p(18)
assert 'ExpRate measures expression-level exact-match accuracy' in p(19)
rows='95.06 65.86|88.20 39.66|84.95 37.35|89.50 41.25|88.93 35.00|91.06 53.12|78.82 22.21|94.63 65.37|92.33 58.35|95.47 70.70'.split('|')
def counts(v,n):
    k=v*n//10000
    return [h for h in [k,k+1] if 2*abs(10000*h-v*n)<=n]
missing=[]
for j,row in enumerate(rows,1):
    assert row in p(8)
    value=int(row.split()[1].replace('.',''))
    valid=counts(value,7644)
    print(j,row,valid)
    if not valid:
        missing.append(j)
        assert counts(value,15288)
        lo=value*7644//10000
        print([(k,100*k/7644)for k in [lo,lo+1]])
assert missing==[2,5,6] and valid==[5404]

# Prior findings in the same manuscript
# Public author manuscript https://arxiv.org/pdf/2606.19939v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260619939.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4fde98353bf8aaca2e915ef3b1af5ff3e1d3e4f57e77177ea3f5a1baf146aef6'
with fitz.open(pdf) as doc:
    assert len(doc)==22
    first=''.join(doc[0].get_text().split())
    for s in ['arXiv:2606.19939v3','DezhiPeng2','MinghuiLiao2','2HuaweiTechnologiesCo.,Ltd.']:
        assert s in first,s
    pg=doc[3]
    text=' '.join(pg.get_text().split())
    assert 'Representative examples of symbol and relation tokens are listed in Table 3.' in text
    assert 'Figure 3: Examples of different token types used in RelAST.' in text
    assert 'Table 3: Ablation studies of DiffMath.' in ' '.join(doc[8].get_text().split())
    loc=pg.search_for('Table 3.')
    refs=[l for l in pg.get_links() if any(l['from'].intersects(r) for r in loc)]
    assert len(refs)==1
    ref=refs[0]
    dest=ref.get('nameddest') or ref.get('name')
    if not dest:
        dests=doc.resolve_names()
        dest=next(name for name,x in dests.items() if name=='figure.caption.3' and x['page']==ref['page'])
    assert dest=='figure.caption.3' and ref['page']==3
    print("Page 4: visible Table 3, linked to",dest,"on PDF page",ref['page']+1)
    print("Table 3 on page 9 reports ablations.")
