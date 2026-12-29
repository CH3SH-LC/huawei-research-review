# Public author manuscript https://arxiv.org/pdf/2602.05891v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260205891.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5a54f6df2387adc23dc7d0d128cc140ce8cc7997c6cec70dac137cbfc8aacaca'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '1 ≤𝑚≤𝑛+ 1' in p(2) and '𝑖=1 1 1 + 10(𝑟−𝑟𝑖)/400' in p(2)
# Positivity of 10**x at every finite x makes every term strictly less than one.
for n in [2,3,10]:
 print(n,'unreachable ranks',[m for m in range(1,n+2) if not 0<m<n])
assert '37 complete contests' in p(4) and '3 Div. 1, 21 Div. 2, 8 Div. 3, and 3 Div. 4' in p(4)
print(37-sum([3,21,8,3]))


assert 'generate 13,691 LLM-produced test cases' in p(2)
assert 'extracted 649 sample test cases' in p(4) and 'augment the test suite, resulting in a total of 13,691' in p(4)
print('net additions with original retained',13691-649,'sum if all new',13691+649)

