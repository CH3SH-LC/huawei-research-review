# https://arxiv.org/pdf/2604.25945v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260425945.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a96f34c2f88eb2b609df8699352b921fd8de5bb6eb4a67ab5ff593d5d40c86a6'
with fitz.open(pdf) as doc:
    assert len(doc)==6
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260425945 PDF verified')
assert '200 to 4,800 samples' in p(6) and 'maintains a clear SSIM margin' in p(6)
assert 'Full model 0.9106 0.9435' in p(6) and '(0.82)' in p(6)
assert '200 500 1000 2000 3000 4800' in p(5)
with fitz.open(pdf) as doc:
    drawings=doc[4].get_drawings()
grid=sorted({round(z['rect'].y0,3)for z in drawings if 230<z['rect'].y0<335 and z['rect'].height<.001 and 229<z['rect'].width<231})
top,bottom=grid[0],grid[-1]
assert abs(top-231.706)<.01 and abs(bottom-332.596)<.01
colors={'NeRF2':(.121,.466,.705),'WRF-GS+':(1,.498,.054),'SwiftWRF':(.172,.627,.172),'BiSplat-WRF':(.839,.152,.156),'BiSplat-WRF+':(.58,.404,.741)}
vals={}
for z in drawings:
    r=z['rect']
    if not(230<r.y0<330 and 208<r.width<210 and len(z['items'])==5):continue
    name,=[key for key,c in colors.items() if max(abs(u-v)for u,v in zip(c,z['color']))<.003]
    points=[z['items'][0][1]]+[x[2]for x in z['items']]
    vals[name]=[round(1-.5*(q.y-top)/(bottom-top),4)for q in points]
    print(name,vals[name])
n,w,s,m,l=[vals[k]for k in colors]
assert s[0]==.728 and m[0]==.724 and l[0]==.7213
assert (n[-1],m[-1],l[-1])==(.78,.9106,.9435)
assert all(min(m[i],l[i])>max(n[i],w[i],s[i]) for i in range(1,6))
assert l[4]>w[-1]
