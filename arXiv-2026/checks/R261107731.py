# Public author manuscript https://arxiv.org/pdf/2611.07731v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261107731.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='27d780d3b3b2348a632ee2b6f20ea8a54dc532c669a8de58b20cefdf7fd6208b'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Pengfei Li2' in page(1) and '2Huawei Technologies Ltd.' in page(1)
 assert 'raise Avg performance over OPD on all three' in page(8)
 assert all(x in page(8) for x in ['+3.63','+2.36','+3.18'])
 rows=re.findall(r'(\S+) ((?:\d+\.\d+ ){7})\d+ (\d+\.\d+)',page(7))
 assert len(rows)==21
 scores={}
 for label,vals,avg in rows:
  assert abs(sum(map(D,vals.split()))/7-D(avg))<D('.005')
  scores.setdefault(label,[]).append(D(avg))
 for name,expected in [('TIP','0.61 2.16 2.78'),('ESR','0.41 -0.58 1.50'),('EOPD','0.83 1.30 2.33'),('O2PD','1.89 4.81 5.29')]:
  gains=[a-b for a,b in zip(scores[name],scores['OPD'])]
  assert gains==list(map(D,expected.split()))
  print(name,' '.join(map(str,gains)),'max',max(gains))
 assert '(7)' in page(6) and 'Algorithm 1 implements (7)' in page(14)
 alg=page(14).split('10:')[1].split('GRADIENT PROOFS')[0]
 assert 'L ←0' in alg and '21: L ←D' in alg and '22: end for 23: update' in alg
 print(alg)
 terms=[1,2]
 loss=0
 for term in terms:loss=term
 print('Illustrative rollout: Eq. (7)',sum(terms),'Algorithm 1',loss)
