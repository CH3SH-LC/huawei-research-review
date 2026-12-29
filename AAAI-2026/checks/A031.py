from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A031.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d9804d72583b6d6906cb3595931553db2d89ba1c25a8ec65220e154dd29ba3ed'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
c={i:t.count('Sec. ?? of Supp.') for i,t in enumerate(pages) if 'Sec. ?? of Supp.' in t}
assert c=={4:2,6:1} and 'optimization preocess' in p(4)
print(c)
