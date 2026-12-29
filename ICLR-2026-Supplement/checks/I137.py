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
    require(9,'zero violation on the chip case','DRC (1.60)','84.48%')
    v=[numbers(m) for m in re.findall(r'DRC ((?:\d+ ){6}\d+\.\d+)',page(9))]
    assert len(v)==6 and all(len(set(c))==6 for c in list(zip(*v))[:6])
    shown=[r[6]for r in v]
    def ranks(skip=None):
        rows=[[] for _ in v]
        for col in range(6):
            live=sorted((v[row][col],row) for row in range(6) if (row,col)!=skip)
            for rank,(_,row)in enumerate(live,1):rows[row].append(rank)
        return [round(D(sum(a))/len(a),2)for a in rows]
    assert ranks()==numbers('3.33 3.67 4.17 4.50 3.83 1.50')
    assert sum(shown)==D('20.27')<21-6*D('.005')
    good=[(i,j)for i in range(6)for j in range(6) if ranks((i,j))==shown]
    assert good==[(5,1),(5,2),(5,3),(5,4)] and v[5][4]==0
    gain=100*(1-sum(v[5][:6])/sum(v[1][:6]))
    assert round(gain,2)==D('84.48')
    print('Full, printed, omission matching all values (zero based), percentage reduction',ranks(),shown,good,round(gain,2))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I137.pdf')
