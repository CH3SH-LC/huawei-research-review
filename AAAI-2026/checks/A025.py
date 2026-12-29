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
    require(7,'12 0.00 0.03 0.25 0.11','24 0.00 0.03 0.21 0.08','0.11 to 0.10','before the onset of training collapse')
    a=sum(numbers('0 .03 .25'))/3
    b=sum(numbers('0 .03 .21'))/3
    assert a+D('.005')<D('.105') and b==D('.08')
    print('12 / 24',a,b,'drop / 降幅',D('.11')-D('.10'),D('.11')-b)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A025.pdf')
