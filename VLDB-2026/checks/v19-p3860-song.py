# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p3860-song.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='bf46ae3e6ee07ab4b6e22e6d49cf036016281953beb72ef7afe5976b006c10ed'
print('v19-p3860-song PDF verified')
a=[.78772,1.52165,2.82819,5.12807,8.11127,13.09698,18.27568,24.05544,27.27591,29.30057,29.28159]
s=[.22055,.42606,.79189,1.43585,2.27115,3.66716,5.84822,11.06551,13.09244,14.65028,15.22643]
loss=[100*(1-y/x)for x,y in zip(a,s)]
assert [round(z) for z in loss]==[72]*6+[68,54,52,50,48]
print('decline by client count',dict(zip([2**j for j in range(11)],map(round,loss))))
print('peak declines vs async, DFV',100*(1-max(s)/max(a)),100*(1-max(s)/29.85419))
if '--vectors' in sys.argv:
    import fitz
    doc=fitz.open(pdf)
    bars=doc[9].get_drawings()
    for color,expect in [((1,.84,0),a),((.12,.47,.71),s)]:
        got=[d['rect'].height for d in bars if d['type']=='s' and d.get('color') and tuple(round(c,2) for c in d['color'])==color and 170<d['rect'].y0<220 and d['rect'].x0<300]
        assert len(got)==11 and max(abs(x-y)for x,y in zip(got,expect))<.001
    print('bar heights matched')
