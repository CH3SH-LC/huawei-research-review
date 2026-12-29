from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AX38631.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a9b40bf7d012b6949f037a8a8efc68f185e6e38f357ba808f68f123022ae353f'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'Avazu and Criteo (Tables 5, 6)' in p(7)
assert 'Table 4: Comparison of AFE and variants on the UGC dataset' in p(7)
assert 'Criteo dataset' in p(7).split('Table 5:')[1][:149] and 'UGC dataset' in p(7).split('Table 6:')[1][:149]
r=re.findall(r'(\d) (0\.\d{4}) (0\.\d{4}) (0\.\d{4}) (0\.\d{4}) (0\.\d{4})',p(7).split('T/S Baseline',1)[1])
assert len(r)==16
diff=[]
for i,(j,*nums) in enumerate(r):
 a,b,c,d,e=map(float,nums)
 if abs(d-max(a,b,c)-e)>.00015:diff.append((i+1,j,round(d-max(a,b,c),4),e))
assert diff==[(6,'6',.004,.0042)]
print(diff)
