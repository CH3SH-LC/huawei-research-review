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
    require(6,'token usage on the HotpotQA dataset is cut by 250×','from 1,394M tokens down to 5.1M tokens')
    a,b,r=numbers('1394 5.1 250')
    lo=(a-D('.5'))/(b+D('.05'));hi=(a+D('.5'))/(b-D('.05'))
    assert lo>r+D('.5')
    print('ratio',round(a/b,4),'bounds',round(lo,4),round(hi,4),'implied final',a/r)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A033.pdf')
