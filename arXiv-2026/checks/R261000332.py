# Public author manuscript https://arxiv.org/pdf/2610.00332v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261000332.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3df9563278e52f21633a88ddb1d592b0c794aea9fd2b00b6d8a203bdac4dab34'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

from decimal import Decimal as D
assert '−log µ(at|st)' in p(21) and 'from 0 to −3' in p(21) and 'from 0 to −200' in p(21) and 'S ≤d' in p(21)
# A nonnegative cost cannot satisfy any strictly negative upper bound.
for bound in [-3,-200]:print('Minimum possible cost meets bound?',0<=bound)
assert 'highest-accuracy baseline GKD-GRPO λ = 0.001' in p(8)
assert p(9).count('GDK-GRPO')==3
assert '11.98 18.56 66.82' in p(7) and '11.44 18.08 34.14' in p(7)
print('Llama FAC gap',D('18.56')-D('18.08'))
assert 'maxτ≤T' in p(5) and 'sT +1 = sT ⊕aT' in p(5)
assert 'exact moment the boundary is crossed' in p(6)
cost=[.5,2]
def prefix_test(T):return max(sum(cost[:t])/t for t in range(1,T+1))
assert prefix_test(1)<=1<prefix_test(2)
print('Before and after current action',prefix_test(1),prefix_test(2))
assert 'C1 = 2, C2 = 0' in p(14) and 'first prefix averages to 3 1' in p(14)
print('Sequence 2 first average',sum([2,0][:1])/1)
for s in ['56.3 63.5 60.6','25.5 53.4 31.0','56.2%, 63.5%, and 60.6%','30.9% on Qwen-GSM']:assert s in p(8),s
for f,t in [('56.3','56.2'),('31.0','30.9')]:print('Figure minus text (pp)',D(f)-D(t))
