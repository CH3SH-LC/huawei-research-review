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
    from hashlib import sha256
    assert sha256(Path(pdf).read_bytes()).hexdigest()=='4b6435952be4ee82e79557dfde28e8402b03e207c6df6bf2ab1f2922b3285213'
    require(1,'Luis Zuin','Huawei Technologies Co., Ltd., Paris, France')
    require(2,'Code, configurations and all run results')
    require(6,'2×5×2 = 20','1200 training runs','Teacher coupling α 0, 0.02, 0.05, 0.10, 0.25 5')
    require(8,'at the fastest rate all are at or below their untrained accuracy')
    require(9,'0 0.02 0.05 0.1 0.25 0.5','Figure 2:')
    require(28,'the five coupling rates (Fig. 9)','Figure 9:')
    with fitz.open(pdf) as doc:
        assert any(l.get('uri')=='https://github.com/lhzuin/disentangling_self_distillation' for l in doc[1].get_links())
        for num,xtop,xleft in [(9,167,151),(28,622,147.7)]:
            pg=doc[num-1]
            ticks=[((x+u)/2,t)for x,y,u,v,t,*_ in pg.get_text('words') if abs(y-xtop)<1.4 and x<(305 if num==9 else 258)]
            assert [v for _,v in ticks]==['0','0.02','0.05','0.1','0.25','0.5'], ticks
            paths=[];grid=set()
            for t in pg.get_cdrawings():
                x,y,u,v=t['rect'];items=t['items']
                if t['type']!='s':continue
                if num==9 and abs(x-144)<0.2 and u-x>150 and abs(y-v)<.01 and 90<y<158:grid.add(round(y,2))
                if abs(x-xleft)>.25 or len(items) not in (4,5) or u-x<75:continue
                assert all(i[0]=='l' for i in items)
                pts=[items[0][1]]+[i[2] for i in items]
                assert all(abs(xt-x)<.15 for (xt,_),(x,y) in zip(ticks,pts))
                paths.append((not t['dashes'].startswith('[]'),pts))
            if num==9:
                one,zero,minus=sorted(grid)
                assert abs(zero-one-(minus-zero))<.05
                assert len(paths)==5 and all(len(p)==6 for _,p in paths)
                val=[(zero-p[4][1])/(zero-one) for _,p in paths]
                assert min(val)>.05 and all(p[5][1]>zero for _,p in paths)
                print('Fig 2a: gains at 0.25 (PDF drawing order)', [round(z,4) for z in val], 'all five at 0.5 below baseline')
            else:
                flags=sorted((dashed,len(p))for dashed,p in paths)
                assert flags==[(False,6)]*2+[(True,5)]*2
                print('Fig 9a (dashed, point count)',flags)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260939494.pdf')
