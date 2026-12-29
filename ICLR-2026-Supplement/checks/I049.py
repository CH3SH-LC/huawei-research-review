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
    require(1,'Renjing Pei','Fenglong Song','Huawei Noah')
    with fitz.open(Path(pdf).parents[1]/'supplements'/'I049.pdf')as doc:
        sm=[' '.join(p.get_text().replace('\xad','').split())for p in doc]
    assert len(sm)==14
    for term in ['Q-Instruct','best results on both Urban100 and Manga109','Urban100 (dB)','Manga109 (dB)']:
        assert term in sm[2]
    for name in ('Urban100','Manga109'):
        vals=list(map(D,sm[2].split(name+' (dB) ')[1].split()[:4]))
        print(name,vals,'Grounding-IQA minus Q-Instruct',vals[-1]-vals[-2])
        if name=='Urban100':assert max(vals)==vals[-1]
        else:assert max(vals)==vals[-2] and vals[-2]-vals[-1]==D('.97')
    assert 'single-object proportions are slightly higher' in sm[6]
    vals=list(map(D,re.findall(r'(\d+\.\d+)%',sm[6].split('(a) Distribution')[0])))
    assert vals[0]==57 and vals[3]==D('56.4')
    print('Single-object difference (pp)',vals[3]-vals[0])

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I049.pdf')
