from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A039.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0f6f0a63ff7968ae5a4657dedfb70d84d5d4cdf6c4e82e433135adb2e63e8894'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
a='α 0.0 0.2 0.4 0.6 0.8 1.0'
def rows(n,t):return p(n).split('Table '+str(t)+':')[0].split(a)[1].strip()
assert rows(6,3)==rows(7,5) and len(rows(6,3).split())==21
assert 'selected early layers N' in p(7) and '4 different state-of-the-art reasoning models' in p(6)
t=p(6).split('Table 1:')[0]
assert t.count('Vanilla')==2 and all(s in t for s in ['71.1 100%','72.9 50.4%','74.5 100%','75.8 50.2%'])
print(rows(7,5),[round(x-y,1) for x,y in [(72.9,71.1),(75.8,74.5),(100,50.4),(100,50.2)]])
