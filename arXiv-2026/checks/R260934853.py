# Public author manuscript https://arxiv.org/pdf/2609.34853v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260934853.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2eea46eaad9d81b276576b40f4451f7bcaa53a33abb816bc59e47d6fac39a173'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

from decimal import Decimal as D
assert 'Seunghun Lee3' in p(1) and '3HUAWEI, Singapore' in p(1)
assert 'ND + LDK trainable scalars' in p(20) and 'FP16' in p(20) and 'FP32' in p(20)
assert 'fixed geometry and codebook size' in p(21) and 'shared storage is excluded' in p(21)
def ranges(left,right):
 h=D('.05')
 return (2*(left-h),2*(left+h)),(right-h,right+h)
m=re.search(r'Field [(]D=16[)]: ([0-9.]+) MiB Field [(]D=32[)]: ([0-9.]+) MiB',p(21))
a,b=ranges(*map(D,m.groups()))
assert a[0]>b[1] and a[1]<D('46.5')
print('Figure C.3 doubled D=16 versus D=32 (MiB)',a,b)
assert '173.3' in p(9) and '346.7' in p(9)
c,d=ranges(D('173.3'),D('346.7'))
assert c[1]>d[0] and c[0]<d[1]
print('Table 3 totals',c,d)
fig=p(9).split('Text query')[1].split('Figure 3:')[0]
assert 'three queries' in p(9) and 'coffee' in fig and 'tea in a glass' in fig
assert fig.count('IoU')==6
print('Inspect Figure 3 on page 9, two rows by three columns',fig)

# Provenance and declared averaging rule. The five reported numbers also occur in an earlier paper.
source=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources'/'R260934853'/'cen25a.pdf'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='f01a493270b895b7113f6973d8c0e04f61f58af729316c9873bbfe43dfbb5296'
with fitz.open(source) as ref:
    older=' '.join(ref[6].get_text().split())
sequence='60.3 44.5 52.6 41.4 46.9'
assert 'Other prior results are as reported' in p(15)
assert 'LEGaussians (Shi et al., 2024) '+sequence.replace(' 46.9',' – – – – 46.9') in p(15)
assert 'LEGAUSSIANS '+sequence in older.upper()
values=[D(v) for v in sequence.split()]
assert sum(values[:4])/4==D('49.7')
print('表 C.1 沿用来源 / Table C.1 inherited values',values)

assert 'The reported mean over scenes is unweighted.' in p(14)
assert 'codebooks (3.00 MiB)' in p(20) and 'shared components are excluded' in p(20)
assert 'three semantic scales' in p(7) and 'K = 256 per scale' in p(7)
margin=sum(values[:4])/4-D('.05')-(values[-1]+D('.05'))
assert margin==D('2.70')
N,L,K=694128,3,256
example=[D(d*(2*N+4*L*K))/2**20+D('3.00')/4 for d in [16,32]]
assert [x.quantize(D('.1'))for x in example]==[D('22.0'),D('43.2')]
print('含固定项的假设示例 / Hypothetical example including fixed storage',example,'MiB')
