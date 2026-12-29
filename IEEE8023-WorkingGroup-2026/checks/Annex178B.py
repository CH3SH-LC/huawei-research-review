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

  assert 'Futurewei, U.S. Subsidiary of Huawei' in pages[0]
  assert 'May 2026 Session' in pages[0] and all('July 2026' in t for t in pages)
  assert all(x in pages[1] for x in ['since May 2026 Session','03 June 2026','25 June 2026'])
  assert '08-Jul-2026' in a['row'] and '/26_07/' in a['source']
  print('Heading May, both footers July, calls in June, archived in July')
