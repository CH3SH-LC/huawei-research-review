# Public author manuscript https://arxiv.org/pdf/2609.25463v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260925463.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='50227e9490920e7923d40a21b45d45dcc1e4a167975b8ea0376db9d60c9ceeb6'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '80 methods: 50 report only a system gain, 17 only an algorithmic gain, 12 both, and one' in p(26)
assert '6 of the 29 methods reporting an algorithmic gain evaluate interactive rollouts' in p(28)
assert '11 of 80 methods do not identify a task' in p(28)
assert 'Finding 3: only 2 of 16 methods' in p(30) and '11 of 43 methods do not name a task (Finding 3)' in p(31)
assert 50+17+12+1==80 and 17+12==29
print('interactive, undisclosed task (original and later)',6/29,2/16,11/80,11/43)
