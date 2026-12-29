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
    require(18,'average accept length greater than 9 at a suffix matching length of 11','Recycling demonstrates the highest update time proportion')
    with fitz.open(pdf)as doc:
        paths=doc[17].get_drawings()
        tick_x=sorted(a['rect'].x0 for a in paths if a['type']=='s' and 140<a['rect'].x0<290 and 208<a['rect'].y0<209 and a['rect'].width<.01 and 70<a['rect'].height<71)
        tick_y=sorted((a['rect'].y0 for a in paths if a['type']=='s' and 135<a['rect'].x0<137 and 210<a['rect'].y0<272 and a['rect'].height<.01 and 164<a['rect'].width<166),reverse=True)
        assert len(tick_x)==10 and len(tick_y)==5
        # Red, blue and green in the legend. Check the dominant channel as well as path order.
        curves=[a for a in paths if len(a['items'])==19 and 143<a['rect'].x0<145 and a['rect'].width>149]
        assert [max(range(3),key=lambda j:a['color'][j])for a in curves]==[0,2,1]
        decoded=[]
        for a in curves:
            assert all(s[0]=='l' for s in a['items'])
            pts=[a['items'][0][1]]+[s[2] for s in a['items']]
            vals=[]
            for i,pt in enumerate(pts):
                x=18*(pt.x-tick_x[0])/(tick_x[-1]-tick_x[0])
                assert abs(x-i)<.001
                vals.append(2+8*(pt.y-tick_y[0])/(tick_y[-1]-tick_y[0]))
            decoded.append(vals)
    sam,eagle,recycling=decoded
    assert [i for i,v in enumerate(sam) if v>9]==[19]
    for i,want in [(11,(6.30,4.40,1.43)),(19,(9.90,4.63,2.14))]:
        result=tuple(round(v,2)for v in (sam[i],eagle[i],sam[i]/eagle[i]))
        assert result==want
        print('Match length, SAM, EAGLE-3, ratio',i,result)
    blocks=page(18).split('SAM Recycling EAGLE-3 PIA ')[1:]
    assert len(blocks)==2
    for size,block in zip((8,14),blocks):
        p=list(map(D,re.findall(r'(\d+\.\d+)%',block.split('Draft Decode Verify Update')[0])))
        assert len(p)==16 and all(abs(sum(p[i:i+4])-100)<=D('.1') for i in range(0,16,4))
        update=p[3::4]
        assert update.index(max(update))==(1 if size==8 else 2)
        print('Update shares, SAM / Recycling / EAGLE-3 / PIA',size,update)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I062.pdf')
