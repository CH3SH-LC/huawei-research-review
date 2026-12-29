# https://arxiv.org/pdf/2609.06099v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260906099.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0fefe06394e9e0a32e12f138f4c639e8d7afd5adb21c77eb000a3e7ed15b16b8'
with fitz.open(pdf) as doc:
    assert len(doc)==24
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260906099 PDF verified')
assert 'significantly outperforms all baselines' in p(11)
for s in ['USPLAT4D [10] 17.63 0.583 0.341 19.63 0.716','PASTEL (Ours) 18.54 0.582 0.335 19.75 0.739']:assert s in p(11)
assert max([450,510,572,583,427,324,362,582])==583
print('SSIM and mSSIM differences',(582-583)/1000,(739-716)/1000)
