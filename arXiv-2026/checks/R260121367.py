# Public author manuscript https://arxiv.org/pdf/2601.21367v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260121367.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='98ff4e870d3e291db4ff1447672df634631f4f028e4143cc02e210b7edcb619f'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'DeepHebb [11] SoftHebb' in p(3) and 'DeepHebb [12] with 3 convolutional layers' in p(3)
assert 'DeepHebb [12] SoftHebb' in p(4)
assert 'SoftHebb:' in p(5).split('[11]')[1].split('[12]')[0]
assert 'Hebbian deep learning without feedback' in p(5).split('[12]')[1].split('[13]')[0]
print('Architecture citations',11,12)
