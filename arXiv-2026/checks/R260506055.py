# https://arxiv.org/pdf/2605.06055v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260506055.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='726aba437b1a192ddaa320e9144d4b500fd4bfe23a8c58663b35f9495b0320f3'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 15]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260506055 PDF verified')
assert 'dispatch latency is reduced by 23.3% and combine latency by 10.8%' in p(15)
with fitz.open(pdf) as doc:
 im=doc[14].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(72,72,540,260),alpha=False)
def height(x):
 c=im.pixel(x,252)
 a=b=252
 while a>0 and im.pixel(x,a-1)==c:a-=1
 while b+1<im.height and im.pixel(x,b+1)==c:b+=1
 return b-a+1
for x,y,s in [(78,135,.233),(547,608,.108)]:
 h,k=height(x),height(y)
 lo,hi=1-(k+3)/(h-3),1-(k-3)/(h+3)
 assert lo<=1-1/(1+s)<=hi
 if x==78:assert hi<s
 print(h,k,lo,hi,1-1/(1+s))
