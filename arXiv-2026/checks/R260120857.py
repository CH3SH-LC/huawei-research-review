# Public author manuscript https://arxiv.org/pdf/2601.20857v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260120857.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dc578138aa0860e549755f0f981124e17914720e3199296a76fa540bdd7ad7eb'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'we compute the average score across scenes for each dataset' in p(8)
assert 'StreetCrafter [41] '+'N/A '*6+'0.157' in p(7)
rows=p(15).split('StreetCrafter [41] Seq')[1].split('Table 6.')[0].split('Seq')
seq={}
for row in rows:seq.setdefault(row.split('-')[0],[]).append(float(row.split()[-1]))
flat=[x for xs in seq.values() for x in xs]
a=sum(flat)/len(flat)
b=sum(sum(xs)/len(xs) for xs in seq.values())/len(seq)
assert len(flat)==7 and len(seq)==5 and min(a,b)-.0005>.1575
print(seq,sum(flat),a,b)


assert 'decrease in SSIM and LPIPS' in p(12)
assert 'LPIPS↓ FreeFix w/o Affine 20.03 0.517 0.317 FreeFix 19.72 0.520 0.287' in p(16)
print('LPIPS delta',.317-.287)

