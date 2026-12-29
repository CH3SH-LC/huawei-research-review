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

  bad=data['request']['url']
  assert bad in [item.get('uri')for item in pdf[2].get_links()]
  assert bad in pages[4]
  alt=data['same_name']
  assert urljoin(a['index'],alt['href'])==alt['source']==bad.replace('/26_0611/','/26_0825/')
  assert alt['index']==a['index'] and alt['index_sha256']==a['index_sha256']
  print('As cited',bad,'\nArchived index entry',alt['source'],'\nNo network request made.')
