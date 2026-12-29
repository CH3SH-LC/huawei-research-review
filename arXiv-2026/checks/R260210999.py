# Public author manuscript https://arxiv.org/pdf/2602.10999v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260210999.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ccebe7c38a8b10f66c144ce440c36a7772d468d1e87d5bd92a77f288ad3d0825'

with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Yusong Lin 1 2' in page(1) and '1Huawei Technologies Co., Ltd' in page(1)
 assert '1,655 problem instances' in page(12)
 assert '29 repositories' in page(15) and 'total task instances: 1655' in page(15)
 a=[int(t) for x,y,r,b,t,*_ in sorted(doc[14].get_text('words'),key=lambda w:w[1]) if 195<x<265 and 223<y<590]
 assert a==[100,20,120,2,4,40,2,87,71,4,11,58,23,3,26,160,26,2,58,5,242,109,34,71,24,119,3,82,110]
 print('Rows:',len(a),'subtotals:',sum(a[:10]),sum(a[10:20]),sum(a[20:]),'sum:',sum(a),'caption minus sum:',1655-sum(a))
 assert len(a)==29 and 1655-sum(a)==39
