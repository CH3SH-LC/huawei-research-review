"""核验两套 VLD 报告值及分层统计。Compare the two VLD summaries and the scene splits."""
import sys, re, hashlib
from pathlib import Path
from decimal import Decimal as D
import fitz

if not __debug__:
    raise SystemExit('Do not use -O / 请关闭 -O')
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers/R250207531.pdf'
h=hashlib.sha256()
with path.open('rb') as f:
    for b in iter(lambda:f.read(262144),b''):
        h.update(b)
assert h.hexdigest()=='250958f8dda6391263d5ac46aa3028589d5b975bc3384ac8a9fc40780598aeda'
with fitz.open(path) as doc:
    assert len(doc)==24
    def page(i):
        return ' '.join(doc[i-1].get_text().split())
    assert 'Huawei Noah' in page(1)
    p8,p9,p11,p12=map(page,(8,9,11,12))
assert '1,000 samples from VLD' in p8 and '500 Haven-type' in p8 and '500 BOP-type' in p8
assert 'Table IV presents metrics on the Haven and BOP' in p11
def row(block,label,n=6):
    s=block.split(label,1)[1].strip()
    out=re.findall(r'\d+\.\d+',s)[:n]
    assert len(out)==n
    return list(map(D,out))
t3,t4=p9.split('TABLE III',1)[1].split('TABLE IV',1)
assert '500 HAVEN-TYPE' in t4 and '500 BOP-TYPE' in t4
ref=row(t3,'DiffusionRenderer [106]')
third=row(t3,'Ours')
haven=row(t4,'Haven-type',7)
bop=row(t4,'BOP-type',7)
overall=row(t4,'Overall',7)
assert third==list(map(D,'96.74 103.92 26.38 21.65 0.83 0.08'.split()))
assert overall==list(map(D,'100.83 117.69 23.70 19.49 0.74 0.11 5.00'.split()))
assert row(p12.split('TABLE VIII',1)[1],'Lighting Cross-Attn',7)==overall
assert row(p12.split('TABLE IX',1)[1],'SH Encoding',7)==overall
assert row(p12.split('TABLE VI',1)[1],'Stage 3 (object-sparse + VLD)',5)[2:]==overall[3:6]
for j,name in enumerate(('FID','FVD','CLIPSIM','PSNR','SSIM','LPIPS')):
    print(name, 'III', third[j], 'IV', overall[j], 'III minus IV', third[j]-overall[j])
    assert third[j]!=overall[j]
    assert (third[j]-ref[j])*(overall[j]-ref[j])>0
    # FID and FVD are distributional. No pooling identity is assumed for them.
    if j>=2:
        assert (haven[j]+bop[j])/D(2)==overall[j]
# Test the range forced by a common nonnegative weighting of the two strata.
for i in (3,4):
    assert third[i]-max(haven[i],bop[i])>D('0.010')
print('两表的比较方向相同。未核验模型输出。 / All comparison directions agree. No model outputs tested.')
