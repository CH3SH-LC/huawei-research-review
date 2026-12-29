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
    require(3,'23303/400','217/40','Table 1:')
    require(4,'40 scenes, 400 image pairs')
    require(5,'400 image pairs across 20 scenes')
    print('Pairs per scene / 每场景平均图像对数',400/40,400/20)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'A020.pdf')
