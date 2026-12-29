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
    require(1,"Yiming Du2","2Huawei Technologies")
    require(5,"High-priority findings (P0/P1) account for 32.4% of references","low-priority findings (P2/P3) for 67.6%","78.2% are labeled supported, 7.4% opposed, and 14.4% uncertain")
    require(15,"Reference findings (defect) Supported Opposed Uncertain Findings 436,551 41,169 80,464","High-priority findings 149,088 6,960 15,793","Tasks with ≥1 high-priority","(Table 9). The 168k tasks")
    def row(label):
        return [int(v.replace(',','')) for v in page(15).split(label,1)[1].split()[:3]]
    counts = row("Uncertain Findings ")
    total = sum(counts)
    high = sum(row("High-priority findings "))
    def pct(n): return round(100*D(n)/total,1)
    assert (total,high)==(558184,171841)
    assert [pct(x) for x in counts]==numbers("78.2 7.4 14.4")
    assert [pct(high),pct(total-high)]==numbers("30.8 69.2")
    assert D("32.4")-pct(high)==D("1.6")
    print("High-priority share",high,total,pct(high),"remainder",pct(total-high))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261200862.pdf')
