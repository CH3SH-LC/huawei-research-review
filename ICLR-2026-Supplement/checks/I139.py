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
    require(1,'Mining Tan3,4','Yuanxin Zhong2','Zhitao Wang2','Siyuan Cheng2')
    s=page(1).split('Siyuan Cheng2',1)[1].split('cmpute',1)[0]
    require(1,'1 Tsinghua University, 2 Huawei Inc., 3 University of Chinese Academy of Sciences 3 MAIS, Institute of Automation, Chinese Academy of Sciences')
    labels=re.findall(r'(\d+)\s+(?=[A-Z])',s)
    assert labels==['1','2','3','3'] and '4' not in labels
    print('Institution numbers',labels)

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I139.pdf')
