# https://arxiv.org/pdf/2611.37870v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261137870.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4e513369deeee20f24383696c1edaaa53ec068bc2cfa8883995d1dabd1f61a74'
with fitz.open(pdf) as doc:
    assert len(doc)==11
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261137870 PDF verified')
from statistics import stdev,pstdev
import re
assert 'visual performance advantage is statistically' in p(6)
assert all(x in p(7) for x in ['2, 105 evaluation episodes across 5 seeds','311 Tasks) 53.42%','51.13%','421 Tasks) 46.18%','110 tasks) 34.60%'])
pairs=re.findall(r'\((\d+) tasks\) ([\d.]+)% ([\d.]+)%',p(7))
assert [int(n) for n,a,b in pairs]==[80,81,90,60]
x,y=[sum(int(r[0])*F(r[i]) for r in pairs)/311 for i in (1,2)]
a,b=[(311*h+110*F('34.60'))/421 for h in (x,F('53.42'))]
print('visual',float(x),float(y),'gap',float(x-y),'all',float(a),float(b))
assert abs(x-F('53.42'))>1 and abs(y-F('51.13'))>1
assert abs(a-F('46.18'))<F(1,200) and b-a>2
assert 100*830/1555<53.415<53.425<100*831/1555
for row,d1,d2 in zip(re.findall(r'Spatial \(500\) (.*?) Object \(500\)',p(7))[:2],[1.37,1.44],[1.68,1.18]):
    z=[int(n)/5 for n in re.findall(r'(\d+)/500',row)]
    print(z,pstdev(z),stdev(z))
    assert str(d1)+'%' in row and {round(pstdev(z),2),round(stdev(z),2)}=={d1,d2}
assert p(7).count('Spatial (500)')==3
t=re.findall(r'\((\d+)/30\) ([\d.]+) / ([\d.]+)',p(9))
assert len(t)==4 and '160.9 / 275.9' in p(9)
steps=sum(int(n)*F(s) for n,s,g in t)/84
allsteps=sum(F(g) for n,s,g in t)/4
assert steps==162 and round(float(allsteps),1)==275.9
print('steps',steps,float(allsteps))
assert 'six perturbation categories' in p(9) and '1003/1537' in p(9) and '1102/1537' in p(9)
v=[tuple(map(int,pair)) for pair in re.findall(r'\((\d+)/(\d+)\)',p(9).split('Table 8:')[1].split('Overall Language Benchmark')[0])]
assert len(v)==12 and [n for a,n in v[::2]]==[n for a,n in v[1::2]]
totals=[sum(n for a,n in v[::2]),sum(a for a,n in v[::2]),sum(a for a,n in v[1::2])]
assert totals==[524,294,333]
print('six categories',totals)
