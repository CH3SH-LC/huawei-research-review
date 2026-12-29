# Public author manuscript https://arxiv.org/pdf/2606.08016v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260608016.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3765a9f6a55b65c077f5ab8586ac21dc405eb96f73f5d034ab6adf06123aa49e'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'RU = 1 |T|' in p(5)
assert 'Indicator function (1 if condition holds, else 0)' in p(13)
for name in ['GPT-4.1','Gemini-2.5-Pro','QwenVL-2.5-7B','IEA-Stage-1']:
 row=p(6).split('Table 2. Experiment results')[1].split(name+' ')[1].split()[:5]
 assert float(row[2])<0
 print(name,row)
assert 'Score from 0 to 10' in p(22) and 'give a negative score' in p(22)
print('RU bounds for a nonempty set of tools',0,1)
