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
    require(1,'Jierun Chen3','Lu Hou3','3 Huawei Technologies Co., Ltd.')
    require(5,'Each experiment is repeated three times','average length reduction ratio relative to Vanilla')
    require(6,'always yields high compression rates','65.4% length reduction and 9.4% accuracy drop on MATH500')
    rows=re.findall(r'(Vanilla|TALE|NoThinking|Dynasor|DEER|CGRS \(ours\)) ((?:\d+\.\d+ \d+ (?:-?\d+\.\d+%|-) ){4}\d+\.\d+ (?:-?\d+\.\d+%|-))',page(5))
    assert len(rows)==42
    diff=[];count=0
    for i,(name,s) in enumerate(rows):
        cells=s.replace('%','').split()
        acc,ln=[D(v) for v in cells[:12:3]],[D(v) for v in cells[1:12:3]]
        if name=='Vanilla':
            assert i%6==0
            base=ln
            if i==24:assert acc[2]==D('91.3')
            continue
        lr=[D(v) for v in cells[2:12:3]]
        derived=[]
        for j,(x,y,t) in enumerate(zip(ln,base,lr)):
            count+=1
            r=100*(1-x/y)
            h=D('.5')
            lo,hi=100*(1-(x+h)/(y-h)),100*(1-(x-h)/(y+h))
            if t+D('.05')<lo or t-D('.05')>hi:
                diff.append((i,j,int(x),int(y),str(t)))
                print('Method row (zero based), task',i,j,'from lengths',r,'reported',t)
            derived.append(r)
        if i==26:
            assert D('91.3')-acc[2]==D('10.4')
        if i==34:
            assert name=='DEER' and max(lr)==D('33.4') and D(cells[-1])==D('35.7')
            assert sum(lr)/4==D('18.35') and sum(acc)/4==D('61.775') and D(cells[-2])==D('56.4')
            print('DEER: accuracy and reduction from displayed lengths',sum(acc)/4,sum(derived)/4)
        if i==38:assert name=='NoThinking' and max(lr)<0 and all(x>y for x,y in zip(ln,base))
    assert count==140 and diff==[(13,0,10860,11316,'6.4'),(25,1,5107,5861,'19.9'),(26,2,1173,3787,'65.4')]

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A012.pdf')
