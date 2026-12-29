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
    require(1,"Yufei Cui2","Prasanna Parthasarathi2","Noah’s Ark Lab, Huawei Technologies Ltd.")
    require(8,"25%, 38%, and 50% of the attention layers","40% 88.2 80.1 93.8 90.6 88.6 81.6","38% (l=12) 50% (l=16)")
    a,b=page(8).split("Table 4:",1)[1].split("Table 5:",1)
    t4=a.split("4k 8k 4k 8k 4k 8k ",1)[1].split()
    assert t4[::7]==["0%","25%","40%","50%"]
    pairs=[t4[7*j+i] for j in range(4) for i in [3,4]]
    assert pairs==b.split("Base ",1)[1].split()[:8]
    assert 100*12/(16/0.5)==37.5
    print("Llama 8B matched pairs", pairs,"12/32 = 37.5%")

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260932579.pdf')
