from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AX40204.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e6bf4fd4bd45d77ea53ad58f15d7081b60820ab3073e970c35b9effbdb024992'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
a,b=p(4).split('Algorithm 2: ToM Alignment via Hedge')
assert '12: t ←t + 1 13: Observing true partner’s action at−1 j' in b
assert 'at j then' in b.split('15: if')[1].split('16:')[0]
assert 'at−1 j then' in a.split('14: if')[1].split('15:')[0]
t=1+1
print('observed',t-1,'referenced',t)
