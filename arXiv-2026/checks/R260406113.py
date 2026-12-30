# https://arxiv.org/pdf/2604.06113v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260406113.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='92b298bcb502ca0207fc970d5f2d925ebdf217eaeae8971f2dbbd4ee739baf7a'
with fitz.open(pdf) as doc:
    assert len(doc)==31
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 9, 13, 29, 30, 31]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260406113 PDF verified')
assert 'GEN3C [14]' in p(3) and '3D cache' in p(3)
assert 'Waymo Open Dataset (WOD) [28] and PandaSet [31]' in p(9)
assert '14. Liu, X.' in p(29) and 'GEN3C:' in p(29) and '(NeurIPS) (2024)' in p(29)
assert 'Vasudevan, V., Wang, W., Anguelov' in p(30)
assert 'PandaSet:' in p(31) and '(ICCV) (2021)' in p(31)
assert 'E3D↓MMDS↓' in p(13) and 'F3D and MMD' in p(13)
print('PDF anchors verified. Compare published author lists and venues manually via the linked CVF and IEEE records.')
