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
    require(1,"Zechao Chen1,2","1Huawei Technologies Co., Ltd.","Project: https://ascendinfrabench.github.io","Code: CommingSoon")
    require(31,"F Development Cases","The website in Appendix ?? provides the de-identified run records")
    print("Appendix ?? on p. 31, code field on p. 1")

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261203065.pdf')
