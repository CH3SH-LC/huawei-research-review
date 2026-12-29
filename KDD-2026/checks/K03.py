# FCN: Fusing Exponential and Linear Cross Network for Click-Through Rate Prediction
# https://arxiv.org/pdf/2407.13349v8
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K03.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='be3f65a31864336bddbe012b59d0b30f3a5dc6da54b7f9d0afe637c9ecfcb5b3'
with fitz.open(p) as pdf:
 assert len(pdf)==11
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5, 6, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'Mean(' in page(5) and '(9)' in page(5) and '(11)' in page(6) and '(12)' in page(6) and 'AUC' in page(8)
odds=math.sqrt(.01/.99*.9/.1)
Lprime=-1/.6
print(odds/(1+odds),Lprime,(1+math.log(.2))*Lprime)
assert odds/(1+odds)<.35<(.01+.9)/2 and Lprime<0<(1+math.log(.2))*Lprime

# Optional second parameter: directory containing raw files from the linked commits.
expected={'FCNv1.py': '0a6cd23fd93c2b18ab6f263a44aaaad1a9c6804728990103f608e449fa0da515', 'FCNv2.py': '5b1b4570101420a2ffb8b24c1dcb5a4552f25cd357efd927a824f0c529ad6657'}
if len(sys.argv)>2:
 def external(name):
  data=(Path(sys.argv[2])/name).read_bytes()
  assert hashlib.sha256(data).hexdigest()==expected[name]
  return data.decode('latin1' if name=='movies.dat' else 'utf-8-sig')
else:
 print('External files not passed. PDF and numerical checks only.')

if len(sys.argv)>2:
 for name in expected:
  src=external(name)
  assert re.search(r'logit = \(.+_logit \+ .+_logit\) \* 0\.5\s+y_pred = self.output_activation\(logit\)',src)

