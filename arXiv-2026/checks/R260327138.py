# https://arxiv.org/pdf/2603.27138v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260327138.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1ba43ccbcc6fef2daeef14267efcc79ef28e47e5f9a7bf31e872d54c60e0d39f'
with fitz.open(pdf) as doc:
    assert len(doc)==7
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260327138 PDF verified')
assert 'speedup over FullKV grows steadily' in p(6)
assert '5.1x speedup over FullKV' in p(6) and '1.31x and 1.21x' in p(6)
with fitz.open(pdf)as doc:
    shapes=doc[5].get_drawings()
def bars(base,width,n,colors):
    rows=sorted([(z['rect'].x0,z['rect'].height,z['fill'][0]) for z in shapes if z['fill'] and abs(z['rect'].width-width)<.02 and abs(z['rect'].y1-base)<.02])
    assert len(rows)==n
    assert all(abs(c-colors[i%len(colors)])<.02 for i,(_,_,c)in enumerate(rows))
    return [h for _,h,_ in rows]
a=bars(160.974,8.33,20,[.58,.25,1,.74])
b=bars(139.84,8.84,9,[.25,1,.74])
ratios=[a[i+3]/a[i]for i in range(0,20,4)]
print('Fig.8',ratios)
assert all(a[i+3]==max(a[i:i+4])for i in range(0,20,4))
assert (a[15]+.01)/(a[12]-.01)<5.05
assert (a[15]-.01)/(a[12]+.01)>(a[19]+.01)/(a[16]-.01)
print('Fig.9',b[3]/b[0],b[5]/b[2],b[8]/b[5])
assert [round(x,2) for x in [b[3]/b[0],b[5]/b[2],b[8]/b[5]]]==[1.35,1.78,1.48]
