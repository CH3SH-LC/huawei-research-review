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
    require(26,'success/failure outcome for','on every one of the')
    require(27,'Table 8: Detailed performance comparison on all 116 tasks in AndroidWorld.')
    require(29,'Success Rate (%) 76.7 74.1 72.4 65.9 62.9 58.6')
    tally=[]
    with fitz.open(pdf) as f:
        for n,count in [(27,20),(28,55),(29,41)]:
            require(n,'K²-Agent mobile-use K²-Agent(Gemini) UI-Venus-72B DroidRun K²-Agent(Gpt-4o)')
            marks=sorted(((y+y1)/2,(x+x1)/2,m) for x,y,x1,y1,m,*_ in f[n-1].get_text('words') if m in ('✓','✗'))
            assert len(marks)==count*6
            rows=[]
            for i in range(0,len(marks),6):
                row=sorted(marks[i:i+6],key=lambda v:v[1])
                assert max(v[0] for v in row)-min(v[0] for v in row)<2
                assert all(abs(x-x0)<2 for (_,x,_),x0 in zip(row,[299,333,375,420,456,497]))
                rows.append([m for y,x,m in row])
            tally.append([sum(v=='✓' for v in col) for col in zip(*rows)])
            print(n,count,tally[-1])
    counts=list(map(sum,zip(*tally)))
    assert counts==[89,86,84,76,74,68]
    def rate(n):return (D(n)*100/116).quantize(D('0.1'))
    assert list(map(rate,counts))==numbers('76.7 74.1 72.4 65.5 63.8 58.6')
    assert [i for i in range(117) if rate(i)==D('65.9')]==[]
    assert [i for i in range(117) if rate(i)==D('62.9')]==[73]
    print('Successes',counts,'rates',list(map(rate,counts)),'gaps',rate(13),rate(15))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I112.pdf')
