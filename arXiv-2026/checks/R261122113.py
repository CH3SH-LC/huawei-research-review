# Public author manuscript https://arxiv.org/pdf/2611.22113v4
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261122113.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='75c9ee747a91c51a76f262d6cdc9db6b971ffc1431067692ce5fb847b434e42c'

from decimal import Decimal as D
with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Qingcan Kang1' in page(1) and '1Huawei Noah’s Ark Lab' in page(1)
 assert 'routing gains +0.5 to +5.6 full-stream points across lags of 2 to 12 passes' in page(9)
 assert 'from 4 passes onward' in page(20) and '(+0.1 to +5.6 points)' in page(20)
 for interval,pair in zip((32,64,96,192),['-0.8 0.1','0.5 1.4','1.8 2.7','5.5 5.6']):
  row=page(21).split(str(interval)+' episodes (',1)[1].split(')',1)[1].split()[:4]
  base,best,rc,td=map(D,row)
  assert [rc-base,td-base]==list(map(D,pair.split()))
  if interval==32:assert max(rc,td)-base<D('0.5')
  print(interval//16,'passes: RC and RC-TD',rc-base,td-base)
