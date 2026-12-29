# Public author manuscript https://arxiv.org/pdf/2603.03781v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260303781.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8a444737c7ee925719bfc59609cf9bc9ca56b18be4cf0f79514e446cc556f9f4'

with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Huawei' in page(1)

 assert 'Each user has a total of 5,149 events' in page(6)
 assert 'Total users 10' in page(10) and 'Total events 51491' in page(10)
 assert 'Events per user (mean) 5149 Events per user (median) 5147' in page(10)
 print('If constant:',5149*10,'median',5149,'reported:',51491,5147,'mean',51491/10)
 assert 5149*10!=51491 and 5149!=5147 and round(51491/10)==5149
 sizes=[718,597,429,229,30]
 scores=[62.95,55.11,47.32,44.54,66.67]
 assert all(str(x) in page(6) for x in sizes) and all(str(x) in page(8) for x in scores)
 total=sum(round(x*n/100) for n,x in zip(sizes,scores))
 print('MemOS',total,sum(sizes),100*total/sum(sizes))
 assert round(100*total/sum(sizes),2)==55.22
