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
    with fitz.open(pdf) as doc:
        spans=[s for b in doc[6].get_text('dict',flags=0)['blocks'] for line in b['lines'] for s in line['spans'] if 72<s['bbox'][1]<340 and s['bbox'][0]>84 and re.fullmatch(r'\d+\.\d+%?',s['text'].strip())]
    assert len(spans)==696, len(spans)
    models='DLinear TimeMixer PatchTST iTransformer'.split()
    rows=[(label,'I'+str(i+1) if i<n else 'all') for label,n in zip('BLW Traffic Weather Electricity SynthDS'.split(),[8,4,4,4,4]) for i in range(n+1)]
    def interval(s):
        a=D(s['text'].strip().rstrip('%'))
        u=D(5).scaleb(a.as_tuple().exponent-1)
        return a-u,a,a+u
    bad=[]; marks=[]
    for j in range(116):
        group=spans[6*j:6*j+6]
        assert '%' in group[-1]['text'] and not any('%' in s['text'] for s in group[:-1])
        values=[interval(s) for s in group[:5]]
        low,x,high=map(min,zip(*values))
        base0,base,base1=values[3]
        p0,p,p1=interval(group[-1])
        lo=max(D(0),100*(1-high/base0));hi=100*(1-low/base1)
        label=(*rows[j//4],models[j%4])
        if p1<lo or p0>hi:
            bad.append(j)
            print(label,'B',base,'min',x,'printed',p,'recalculated',round(100*(1-x/base),3),'bounds',round(lo,4),round(hi,4))
        for s,(_,a,_) in zip(group,values):
            if 'Medi' in s['font'] and a>x:
                marks.append(j);print('bold',label,a,'minimum',x)
    assert bad==[43,57,88]
    assert marks==[38,39,43,46,47,51,57,75]

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A029.pdf')
