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
    require(1, '2605.29893v2','Bo Yang2','Zhinuo Zhou2','2 Huawei Technologies')
    require(4,'gold set containing 189 trajectories and 657 step-level annotations')
    require(5,'1,731 trajectories with 2,956 step-level annotations','1,920 trajectories with 3,613','10.0% of all trajectories','18.2% of all redundant steps','3.40 redundant steps per trajectory','1.71 in the Phase 2 split')
    require(18,'193 trajectories comprise 189 trajectories','657 step-level annotations in total','4 trajec')
    a,b=189,1731
    x,y=657,2956
    assert a+b==1920 and x+y==3613
    def values(n):
        return (round(100*D(n)/(n+b),1),round(D(x)/n,2))
    assert values(a)==(D('9.8'),D('3.48'))
    assert values(a+4)==(D('10.0'),D('3.40'))
    assert round(100*D(x)/(x+y),1)==D('18.2')
    assert round(D(y)/b,2)==D('1.71') and round(D(x+y)/(a+b),2)==D('1.88')
    print('轨迹总数 / total, 第一阶段比例 % / share, 平均步数 / mean')
    for n in (a,a+4):print(n+b,*values(n))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260529893.pdf')
