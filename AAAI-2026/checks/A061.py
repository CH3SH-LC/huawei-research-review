from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A061.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='978b7c9114098e3426abeb46842842ce90935499942e75ce9726eee438403a10'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert all('Qwen2.5-VL-3B' in p(n) for n in (6,7))
for key in ['LoRA','DoRA','MoRA']:
 a=p(6).split(key+'* ')[1].split()[:11]
 b=p(7).split(key+' ')[1].split()[:5]
 m=sum(map(float,a[3:10]))/7
 assert round(m,2)==float(a[10])
 print(key,a[0],b[0],m,a[10],b[4])
assert all(s in p(6) for s in ['LoRA* 7.82%','DoRA* 7.99%','48.00 67.05','48.67 69.42'])
assert 'LoRA 7.99% 2.42× 2.5 21.4 70.41 DoRA 7.82% 1.58× 2.0 21.7 67.05 MoRA 0.78% 1.25× 5.2 20.6 69.42' in p(7)
