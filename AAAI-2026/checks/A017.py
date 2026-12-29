from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A017.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4374c03e82a21a1919dd3b15e9bc5d869da6eab3e59af7d8241131991c172943'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'q=1 exp' in p(4) and p(4).split('(4)')[0][-107:].count('sVL jp')==2
rows=re.findall(r'(?:\d+\.\d \d+ ){4}\d+\.\d \d+',p(5).split('Table 1:')[0])
assert len(rows)==10
for col,v,old,new in [(2,89.9,9,8),(6,91.7,3,4)]:
 pairs=[(float(r.split()[col]),int(r.split()[col+1])) for r in rows]
 assert (v,old) in pairs and 1+sum(x>v for x,_ in pairs)==new
 print(v,old,new)
