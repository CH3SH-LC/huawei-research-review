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
    require(7,'throughput of TyphoonMLA divided by the best of the two baselines','batch sizes, achieving speedups between 1.2× and 3×')
    with fitz.open(pdf)as doc:
        for pn in (7,8):
            shapes=[a for a in doc[pn-1].get_drawings()if a['fill']and 0.4<a['fill'][0]<1]
            legend=[a for a in shapes if a['rect'].width>9]
            assert len(legend)==3
            colors=[a['fill']for a in sorted(legend,key=lambda a:a['rect'].x0)]
            bars=[a for a in shapes if 2.4<a['rect'].width<2.7]
            assert len(bars)==270
            # Ascending y at the zero baseline, then ascending x. Each panel contains five triplets.
            bars.sort(key=lambda a:(round(a['rect'].y1,2),a['rect'].x0))
            assert len(set(round(a['rect'].y1,2)for a in bars))==3
            v=[]
            for i in range(0,len(bars),3):
                block=bars[i:i+3]
                assert [a['fill']for a in block]==colors
                assert len({round(a['rect'].y1,2)for a in block})==1
                x,y,z=(a['rect'].height for a in block)
                assert z>0
                v.append(z/max(x,y) if min(x,y)>0 else None)
            print('Figure',pn-5,'max complete-case ratio',max(a for a in v if a is not None))
            for j,batch in enumerate((64,128,256,512,1024)):
                row=[a for a in v[j::5]if a is not None];smaller=sum(s<1 for s in row)
                if j<2 or pn==8:assert len(row)==18
                if not row:continue
                print('batch',batch,'complete',len(row),'below best',smaller,'min ratio',round(min(row),6),'max ratio',round(max(row),6))
                if j==0:
                    assert smaller==(17 if pn==7 else 18)
                    assert abs(min(row)-(.901418 if pn==7 else .866535))<.00001
                if pn==7 and j==1:assert abs(min(row)-1.072162)<.00001
            if pn==8:assert round(max(v),2)==3.24

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I019.pdf')
