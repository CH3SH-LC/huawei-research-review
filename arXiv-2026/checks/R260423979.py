# https://arxiv.org/pdf/2604.23979v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260423979.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ee9b27d76a9265fefc37f32271e8053d36ddce9ed0806982dc775656e667311a'
with fitz.open(pdf) as doc:
    assert len(doc)==10
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 8, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260423979 PDF verified')
import re
v=p(9)
assert v.count('geometric mean')==4
assert '6.23× and 7.77×' in p(1) and '97.54× and 5.85×' in p(1)
assert 'IGCR(𝑚) with the BBD' in p(8) and 'notes the Bicgstab iteration' in v
assert 'the speedups reach 198.25×' in v and '162.87 2.06× 319.35×' in v
rows=re.findall(r'(\d+\.\d\d) \d+ (\d+\.\d\d) (\d+\.\d\d|–) (\d+\.\d\d)× (\d+\.\d\d|–)',v)
assert len(rows)==25
h=F(1,200)
bad=[]
for j,(s,t,u,a,c)in enumerate(rows,1):
    for x,y,label in [(t,a,'PETSc'),(u,c,'PDS')]:
        if x=='–':continue
        lo,hi=(F(x)-h)/(F(s)+h),(F(x)+h)/(F(s)-h)
        if lo>F(y)+h or hi<F(y)-h:
            print('row across Tables 5 and 6',j,label,x,s,y,float(lo),float(hi))
            bad.append((j,label))
assert bad==[(j,'PETSc') for j in (4,7,15,18,19,22)]
for group,expected,counts in [(rows[:13],['6.23','97.54'],[13,9]),(rows[13:],['7.77','5.85'],[12,12])]:
    for col,value,n in zip([3,4],expected,counts):
        z=[F(row[col])for row in group if row[col]!='–']
        assert len(z)==n and abs(sum(z)/n-F(value))<h
        assert math.prod(x+h for x in z)<(F(value)-h)**n
        print(n,float(sum(z)/n),float(math.prod(z))**(1/n))
assert '24216405 100%' in p(8) and '1059397 5%' in p(8)
assert round(F(1059397*100,24216405))==4
assert 'net6 60 441.32 60 125.3 3.53' in p(8)
assert (F('441.32')+h)/(F('125.3')-10*h)<F('3.525')
print('net6',441.32/125.3,'step 10',1059397*100/24216405)
