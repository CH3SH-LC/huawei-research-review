# https://arxiv.org/pdf/2603.09411v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260309411.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0c4b4270ed312200a7339dabc4da197f1563ff0edefd74135f358016f3c61484'
with fitz.open(pdf) as doc:
    assert len(doc)==31
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 9, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260309411 PDF verified')
assert 'official evaluation server' in p(9) and 'AP50 PL BD BR GTF SV LV SH TC BC ST SBF RA HA SP HC' in p(11)
# Official DOTA_devkit/dota_evaluation_task1.py read as text, lines 289-312.
# SHA256 c334f2986ba83e368f13f1e36bc93cba88f728ac24e61049ac8a3545c59e346b
for prefix in ['LSKNet-S [26] LSKNet-S 31.0M 161G 146.2 ','YOLO26m-obb [38] YOLO26m 21.2M 183G 10.2 ']:
 avg,*v=map(F,p(11).split(prefix)[1].split()[:16])
 assert len(v)==15 and abs(sum(v)/15-avg)>F('.1')
 print(float(avg),float(sum(v)/15))
