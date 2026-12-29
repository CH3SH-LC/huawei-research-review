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

  t=pages[2]
  for phrase in ('the noise power of PD W','the responsivity of PD A/W','the input-referred noise spectral density of TIA','the noise bandwidth of TIA Hz'):
   assert phrase in t, t
  # Manual formula transcription from the image. Coordinates are exponents of A, W, Hz.
  A,W,Hz=(1,0,0),(0,1,0),(0,0,1)
  def scale(x,r): return tuple(a*r for a in x)
  def mul(*args): return tuple(map(sum,zip(*args)))
  R=mul(A,scale(W,-1))
  IRN=mul(A,scale(Hz,-0.5))
  signal,tia,tx,pd=[scale(x,2) for x in (mul(R,W),mul(IRN,scale(Hz,.5)),mul(R,W),W)]
  print('A,W,Hz exponents for numerator, TIA, TX, PD:',signal,tia,tx,pd)
  assert signal==tia==tx==(2,0,0) and pd==(0,2,0)
  assert 'RX SNR' in pages[3]
  penalties=[20*math.log10(irn*math.sqrt(bw)/r) for r,irn,bw in [(.75,1,1),(1,1.5,1),(1,1,2),(.75,1.5,2)]]
  assert [round(x,1) for x in penalties]==[2.5,3.5,3.0,9.0]
  print('Reduced formula on page 4, dB:',penalties)
