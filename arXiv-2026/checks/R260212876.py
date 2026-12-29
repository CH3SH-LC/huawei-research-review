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
    require(1,"Xiaohan Yu7, Lang Mei7, Chong Chen7","7Huawei Cloud BU")
    require(5,"Total questions 300","Success Rate to measure whether tasks are completed successfully")
    require(6,"Pass@1","OmniSeeker (Ours)","GPT-4o 11.41","average Success Rate of 68.03%")
    # Category shares transcribed from the legend at the left of Figure 2.
    def recover(n,p,places):
        tol=D(5)*D(10)**(-places-1)
        feasible=[k for k in range(n+1) if abs(D(100)*k/n-p)<=tol]
        assert len(feasible)==1,(n,p,feasible)
        return feasible[0]
    groups=[recover(300,p,1) for p in numbers("16.7 16.7 25.0 25.0 16.7")]
    assert groups==[50,50,75,75,50] and sum(groups)==300
    data=[D(t) for t in re.findall(r"(?<![\d.])\d{1,3}\.\d\d(?!\d)",page(6).split("during multi-step",1)[0])]
    assert len(data)==264
    bad={}
    for j in range(22):
        printed,*cells=data[j*12:j*12+6]
        counts=[recover(n,r,2) for n,r in zip(groups,cells)]
        exact=D(100)*sum(counts)/300
        if abs(exact-printed)>D("0.005"):
            bad[j]=str(printed),sum(counts)
            assert abs(sum(n*p for n,p in zip(groups,cells))/300-printed)>D("0.01")
            assert abs(sum(cells)/5-printed)>D("0.01")
            print(j+1,counts,printed,round(exact,2))
        if j>0: assert exact<40
    assert bad=={0:("68.03",204),1:("39.13",117),2:("22.90",68),15:("11.41",34)}

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260212876.pdf')
