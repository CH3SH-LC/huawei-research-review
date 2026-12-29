from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A065.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4e0b3a724904466aa5b01ffe3cf22232a0af2db8d83d98b6846761060987d7f2'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert '7.39% compared to explicit methods (ADA, DDPM)' in p(6) and '85.74%' in p(6)
assert 'across CT' in p(6) and 'OCT Retinal OCT' in p(6)
a,b,c=[[float(x) for x in re.findall(r'(\d+\.\d)±',p(5).split(m+' ')[1])[:9]] for m in ['ADA','DDPM','AILS(Ours)']]
w=[3421,22433,156,2005,1000,7180,624,400,47280]
assert all('/'+format(x,',') in p(6) for x in w)
x,y,z=[sum(r)/9 for r in [a,b,c]]
assert z-max(x,y)-.1>7.92
print(x,y,z,z-(x+y)/2,100*(2*z/(x+y)-1),sum(t*v for t,v in zip(w,c))/sum(w))
