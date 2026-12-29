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

  assert 'For DR scenario' in pages[7] and '0.1dB@500m(2km, 4km)' in pages[7]
  assert '4km_CD' in pages[7]
  vals=re.findall(r'@4km[m]*',pages[8])
  assert len(vals)==6 and vals[3]=='@4kmm' and vals.count('@4km')==5
  print('Distance labels in table order',vals)
