from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A049.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='89605a878538862ea587a25d17fd71704e4f56477b5efc56d1da663cc244e9e0'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'winning scores ranging from 1.28 to 1.72' in p(7)
v=list(map(float,re.findall(r'1\.\d\d',p(7).split('Round 2 French')[1].split('Table 2:')[0])))
assert len(v)==18 and min(v)==1.28 and max(v)==1.88 and min(v[::3])==1.36
print(min(v),max(v),min(v[::3]))
