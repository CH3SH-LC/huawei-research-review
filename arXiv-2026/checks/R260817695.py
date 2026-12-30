# Public author manuscript https://arxiv.org/pdf/2608.17695v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260817695.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2e68b45bd2d71b5bea4547916690d6dbc8717cb59630856e4cac22aae7dc84f8'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for j,n in enumerate((11,12,12,13,13,14,14),1):
 t=re.split(r'Table [0-9]:',p(n).split(f'Table {j}:')[1])[0]
 assert ('0.292 18.48 0.655' if j==5 else '0.178 22.72 0.748') in t
 header='PSNR↑SSIM↑' if j<3 else 'SSIM↑PSNR↑'
 assert header in t
 print(j,header)
assert 'Table 6 presents' in p(13) and 'UniPC' in p(13) and 'DPM++' in p(13)
assert 'Table 6: Empirical analysis of lightweight substitution intervals. Methods ODE solver' in p(14)
assert 'Table 7: Compatibility analysis results between MDD and efficient ODE solvers. Interval' in p(14)
print('Table 6 lists solvers. Table 7 lists intervals.')


assert 'MDD w/o rescaling' in p(12) and 'MMD without rescaling' in p(12)
assert 'latency of MDD with SRDiffusion' in p(14) and 'DMC (Ours)' in p(14)
print('Labels: table MDD vs prose MMD, prose MDD vs legend DMC')
