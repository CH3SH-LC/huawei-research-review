# https://arxiv.org/pdf/2612.35007v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261235007.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='acc49575efb5225720944ba5fc2ab405ab2795f173fbbdc062a414fcf6d42d9d'
with fitz.open(pdf) as doc:
    assert len(doc)==24
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 6, 13, 14, 15]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261235007 PDF verified')
assert '(3)' in p(3) and 'Proposition 1' in p(4) and '(14)' in p(6)
assert 'The first factor is exactly the Pearson' in p(13)
assert 'the log-probability of an order is convex' in p(14) and '−log' in p(14)
assert 'is the variance of the log-confidence' in p(15)
a,b=F(3,4),F(1,4)
def q(beta):return a**beta/(a**beta+b**beta)
assert q(2)**2==F(81,100)>q(1)*q(3)==F(81,112)
likelihood=[x*F(1,2) for x in (a,b)]
posterior=[x/sum(likelihood)for x in likelihood]
uniform=[F(1,2)]*2
chi2=sum((x-y)**2/y for x,y in zip(posterior,uniform))
assert chi2==F(1,4)==F(1,2)**2
print('Midpoint products',q(2)**2,q(1)*q(3),'chi^2',chi2,'sqrt',F(1,2))

# Prior findings in the same manuscript
"""Check the identified passages and recalculate selected values.
核对所引原文并复算所列值。See the report for interpretation and limits.
"""
from decimal import Decimal as D
from pathlib import Path
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        pages=[' '.join(p.get_text().replace('\xad','').split()) for p in doc]
    def page(n): return pages[n-1]
    def require(n,*fragments):
        for text in fragments:
            assert text in page(n), (n,text)
    def numbers(text):return [D(t) for t in text.split()]
    require(1,'2612.35007v1','Paris Research Center, Huawei Technologies')
    require(9,'Full numerical results are reported in Appendix C.2.')
    require(10,'bottom row shows','trajectory-based setting','Dashed lines denote the corresponding baselines.')
    require(20,'Tables 4 and 5 report the full results for the fixed temperatures')
    require(21,'Table 5: Sensitivity across fixed','trajectory-based method')
    t=page(21).split('Table 5:')[0]
    table=[]
    for i,part in enumerate(t.split('τ = ')[1:]):
        row=part.split()
        assert int(row[0])==[1,2,4][i] and len(row)==13
        table.append([float(row[z]) for z in [2,5,8,11]])
    assert len(table)==3
    with fitz.open(pdf) as f:
        pg=f[9]
        shapes=pg.get_drawings()
        words=pg.get_text('words')
    # Each grey, long dashed stroke is a baseline. Grid strokes are lighter grey.
    baselines=sorted([a['rect'] for a in shapes if 178<a['rect'].y0<242
                      and a['rect'].width>65 and a['color'] and .34<a['color'][0]<.36],
                     key=lambda box:box.x0)
    assert len(baselines)==4
    wrong=[]
    for j,(name,base) in enumerate(zip(['GSM8K','MATH','Countdown','Sudoku'],baselines)):
        ticks=sorted((int(label),(y0+y1)/2) for x0,y0,x1,y1,label,*_ in words
                     if label.isdigit() and 170<y0<243 and 0<base.x0-x1<7)
        assert len(ticks)>=2
        # Anchor the scale to the PDF grid lines paired with the printed tick labels.
        grid=[a['rect'].y0 for a in shapes if a['color'] and .68<a['color'][0]<.70
              and abs(a['rect'].x0-base.x0)<.02 and a['rect'].width>65]
        def snap_to_grid(y):
            ordinate=min(grid,key=lambda g:abs(g-y))
            assert abs(ordinate-y)<.1
            return ordinate
        spacing=(snap_to_grid(ticks[0][1])-snap_to_grid(ticks[-1][1]))/(ticks[-1][0]-ticks[0][0])
        assert spacing>0
        temps=sorted(((x0+x1)/2,int(label))for x0,y0,x1,y1,label,*_ in words
                     if label in ('1','2','4') and 244<y0<253 and base.x0<x0<base.x1)
        assert [q[1]for q in temps]==[1,2,4]
        plotted=[]
        for ix,(x,tau) in enumerate(temps):
            marks=[a['rect'] for a in shapes if a['fill'] and max(a['fill'])-min(a['fill'])>.2
                   and 2.4<a['rect'].width<2.55 and abs((a['rect'].x0+a['rect'].x1)/2-x)<.1
                   and 180<a['rect'].y0<242]
            assert len(marks)==1
            y=(marks[0].y0+marks[0].y1)/2
            ref=table[ix][j]
            val=(base.y0-y)/spacing
            plotted.append(val)
            print(name,'tau',tau,'baseline y %.3f, point y %.3f, pt per pp %.5f'%(base.y0,y,spacing),
                  '图 / plot %+.3f, 表 / table %+.2f'%(val,ref))
            if ref>.05 and val<-.1:wrong.append((name,tau))
        assert max(range(3),key=lambda i:plotted[i])==max(range(3),key=lambda i:table[i][j])
    assert wrong==[('MATH',1),('MATH',4),('Countdown',2)]
    print('反向差异 / opposite directions',wrong)


check(pdf)
