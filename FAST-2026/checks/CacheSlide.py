# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CacheSlide.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='45d679439d68a9ec133dfe386467fe091bbce3330b641a6b03ebe3e8fbaee927'
print('CacheSlide PDF verified')
# Inclusive horizontal extents of solid-color interiors on the original page-11 bitmap.
tri=[(251,273),(972,993),(1707,1727),(246,265),(962,983),(1712,1733),(303,323),(1013,1034),(1701,1723)]
star=[(320,345),(991,1014),(1758,1779),(342,363),(988,1007),(1812,1832),(319,342),(1022,1045),(1726,1747)]
delta=[(sum(s)-sum(t))/2 for s,t in zip(star,tri)]
assert min(delta)>0
print('star minus triangle, pixels',delta)
# Optional direct extraction with PyMuPDF: python CacheSlide.py PDF_PATH --pixels
if '--pixels' in sys.argv[2:]:
    import fitz,re
    with fitz.open(pdf) as d:
        ref,=[v[0] for v in d[10].get_images() if v[2:4]==(2249,873)]
        pix=fitz.Pixmap(d,ref)
        assert pix.n==3
        raw=pix.samples
    for color,target in [((111,168,220),tri),((228,26,28),star)]:
        cells=[[] for _ in range(9)]
        for m in re.finditer(re.escape(bytes(color)),raw):
            if m.start()%3: continue
            y,x=divmod(m.start()//3,2249)
            if y<100: continue
            idx=3*((y>345)+(y>583))+(x>827)+(x>1545)
            cells[idx].append(x)
        assert [(min(c),max(c)) for c in cells]==target
    print('Embedded bitmap verified')
for v in [(0,1),(1,0)]:
    cosine=v[0]
    distance=(1-v[0])**2+v[1]**2
    print('cosine, squared distance, remove:',cosine,distance,cosine<0.12)
    assert (cosine<0.12)==(distance==2)
S={1,2,3,4}
selected={1,2}
selected.remove(1)
selected=S-selected
assert len(selected)==3
