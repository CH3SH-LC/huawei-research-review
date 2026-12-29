# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/e36b276fdade9ed7f8e680cb2f1658ba-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I110.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b8aab4c902ee11c31874f300942d582635a566fd91f502947626325023aad767'
with fitz.open(pdf) as doc:
    assert len(doc)==57
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 7, 8, 24, 25]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I110 PDF verified')
assert 'Group Relative Policy Optimization (GRPO)' in p(4)
assert all('GPRO' in p(i) for i in (7,8))
assert p(24).count('GRPO+VPO+GPRO')==3 and '100-step GRPO' in p(24)
assert 'via GPRO training' in p(25) and 'same GRPO objective' in p(25)
print('Three GRPO+VPO+GPRO rows on p24. Table 13 on p25 uses GPRO while E.6 specifies GRPO.')
