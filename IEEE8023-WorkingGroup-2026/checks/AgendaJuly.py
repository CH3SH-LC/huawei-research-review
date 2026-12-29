# Python 3.10+ with PyMuPDF. Inputs are the complete, unchanged slides.
import sys, math, re, hashlib, json, unicodedata
from pathlib import Path
from urllib.parse import urljoin
import fitz
if not __debug__: raise RuntimeError('Do not disable assertions')
base=Path(__file__).resolve().parents[1]
k=Path(__file__).stem
data=json.loads((base/'evidence'/k/'agenda.json').read_bytes())
files=[Path(x)for x in sys.argv[1:]] or [base/'papers'/a['local'] for a in data['files']]
assert len(files)==len(data['files'])
for path,a in zip(files,data['files']):
 assert hashlib.sha256(path.read_bytes()).hexdigest()==a['sha256']
 assert urljoin(a['index'],a['href'])==a['source']
 with fitz.open(path) as pdf:
  assert len(pdf)==a['pages']
  pages=[' '.join(unicodedata.normalize('NFKC',p.get_text()).split()) for p in pdf]
  assert 'Huawei' in pages[0]
  print(path.name)

  assert 'Tom Issenhuth, Huawei, Optical Track Lead Editor' in pages[0]
  m=re.search(r'so far\): (.*?) \(count (\d+)\)',pages[-1])
  ids=re.findall(r'\bL?\d+\b',m[1])
  digits=set(n for n in ids if n.isdigit())
  count=int(m[2])
  print('IDs:',ids,'reported',count,'entries',len(ids),'unique',len(set(ids)),'unique numeric only',len(digits))
  assert len(ids)>count and len(set(ids))>count and len(digits)>count
  assert [len(ids),len(set(ids)),len(digits),count]==a['counts']
