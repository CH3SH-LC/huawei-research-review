# Public author manuscript https://arxiv.org/pdf/2606.23299v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260623299.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e90c5a48dc60196e2d6c86320ab811cd43b3efb396489f11c0f222c1340e4bdf'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'MIK and CORAL instance sets' in p(5) and 'we adopt Runtime as the primary evaluation metric for these datasets' in p(5)
s=p(6).split('MIK (Atamtürk 2003)')[1].split('Default')[0]
assert s.count('Time (s)')==s.count('PDI')==2
assert 'Default 0.204 - - 99.6' in p(6)
assert 'For each dataset, we report the average PDI' in p(6)
print(s)
