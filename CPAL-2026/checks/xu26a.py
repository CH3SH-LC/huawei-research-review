# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'xu26a.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='eff094cfe082553fcce083a6c89ea6323628b0d116b6fac324d3815bc29e13fd'
print('xu26a PDF verified')
def means(row,ood,all6):
    a=F(sum(row[2:]),40)
    b=F(sum(row),60)
    print('OOD, all:',float(a),float(b))
    assert abs(a-F(ood))>F('0.1') and abs(b-F(all6))>F('0.1')
    return b
gpt=means([814,536,862,790,389,173],'33.8','45.0')
means([898,630,894,851,444,246],'60.7','65.9')
means([2780,4974,2086,2812,5073,7073],'421.1','410.0')
tata=F(sum([840,613,947,853,416,249]),60)
assert round(float(tata),1)==65.3
assert round(float(tata-gpt),1)==5.9
print('Qwen2.5-3B recalculated gap (pp)',float(tata-gpt))
