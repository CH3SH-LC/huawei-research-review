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
    def prove(pg,start,end,coeffs,target):
        body=page(pg).split(start,1)[1].split(end,1)[0]
        width=7 if pg==6 else 5
        rows=[]
        for label,mult in coeffs:
            a=body.split(label,1)[1]
            cells=list(map(D,re.findall(r'\b[0-9]{1,2}\.\d+\b',a)[:width+1]))
            assert len(cells)==width+1
            rows.append((label,mult,cells))
            print(label,cells)
        total=[sum(m*c[j] for _,m,c in rows) for j in range(width+1)]
        print('Components and summary / 分项与汇总',total)
        gap=min(total[:-1])-total[-1]
        assert gap==D(target)
        # Conservative rounding allowance, even if every component had only one decimal.
        margin=(D('.055') if pg==6 else D('.01'))*sum(abs(q)for _,q,_ in rows)
        assert gap>margin
        print('Gap / 差额',gap,'allowance / 舍入余量',margin)
        if pg==7:
            means={label:sum(c[:-1])/5 for label,_,c in rows}
            assert means['VideoSwin']>means['SlowFast']>means['UniFormerV2']
            print('Equal means / 等权均值',means)
    prove(7,'Method MuseV SVD CogV Mora HD Mean','Table 10:',[('VideoSwin',2),('SlowFast',-2),('UniFormerV2',-1)],'8.42')
    prove(6,'MuseV SVD CogV Mora Sora Kling HD Top-1','Table 5:',[('SlowFast',2),('TPN',-2),('TimeSformer',1),('UniFormerV2',1),('MViTv2-S',-3)],'2.13')

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A022.pdf')
