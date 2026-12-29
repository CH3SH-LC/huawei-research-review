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
    require(1,'Haiming Yao 1,3','Wei You3','3Advanced Computing and Storage Lab, Huawei Technologies Co. Ltd')
    require(2,'+8.37 % ∆m')
    require(5,'highest ∆m (+6.13%)')
    require(6,'67.21 61.93 62.35 17.97','70.21 59.15 62.29 19.26 -0.64','73.14 63.06 64.86 14.59 +8.37')
    require(6,'Single-task 22.43 0.814 36.73','TADFormer 26.47 0.593 42.15 6.47 +7.09','TDSS(Ours) 20.72 0.598 40.75 3.27 +15.03')
    def corners(v):
        h=D(5).scaleb(v.as_tuple().exponent-1)
        return v-h,v,v+h
    def bounds(v,b,signs):
        # On positive inputs, each ratio is monotone in both arguments.
        intervals=[]
        assert len(v)==len(b)==len(signs)
        for a,c,t in zip(v,b,signs):
            intervals.append(sorted(t*100*(x/y-1) for x,y in zip(corners(a),reversed(corners(c)))))
        return tuple(sum(values)/len(v) for values in zip(*intervals))
    table1=page(6).split('Table 1:')[0]
    table2=page(6).split('Single-task 22.43')[1].split('Table 2:')[0]
    r1=re.findall(r'((?:\d\d\.\d+ ){4})([-+]\d+\.\d+)',table1)
    r2=re.findall(r'(\d\d\.\d+ 0\.\d+ \d\d\.\d+) \d+\.\d+ ([-+]\d+\.\d+)',table2)
    assert len(r1)==18 and len(r2)==5
    for rows,baseline,signs,expected in [
        (r1,'67.21 61.93 62.35 17.97',[1,1,1,-1],['-0.64']),
        (r2,'22.43 0.814 36.73',[-1,-1,1],['+7.09'])]:
        misses=[]
        for score,total in rows:
            lo,m,hi=bounds(numbers(score),numbers(baseline),signs)
            l,_,u=corners(D(total))
            if hi<l or lo>u:misses.append(total)
            if total in expected or total in ('+8.37','+15.03'):print(score, total, 'low, nominal, high',lo,m,hi)
        assert misses==expected,misses

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A013.pdf')
