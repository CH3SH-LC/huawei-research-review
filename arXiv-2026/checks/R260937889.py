"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对署名作者稿和指定表格。脚本只读 PDF，不调用任何模型。
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import hashlib
import re
import sys
import fitz


def check(pdf):
    with Path(pdf).open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(262144), b""):
            digest.update(block)
    assert digest.hexdigest() == "9fb4eef17fdc7eeffae179038be64cea75e2bf75123ff246f0ce285b8248b9d2"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 23 and "arXiv:2609.37889v1" in pages[0]
        assert "Zhinuo Zhou3 Xialiang Tong3" in pages[0] and "3 Noah’s Ark Lab, Huawei Technologies" in pages[0]
    assert "average performance is defined" in pages[6]
    t=pages[21].split("Table 8:")[1]
    assert "held-out validation set" in t and "average validation performance" in t
    assert "1 (default) 11 25.340" in t
    # Consume the six task values, reported mean and delta after the parameter count.
    rows=re.findall(r"\d{2}\.\d{3} ((?:\d{2}\.\d{2} ){7})[−+-]?(\d\.\d{2})",t)
    assert len(rows)==5,rows
    means=[]
    for i,(line,delta) in enumerate(rows):
        *values,reported=map(D,line.split())
        calculated=sum(values)/6
        means.append(calculated)
        print("delta",i,"sum",sum(values),"mean",calculated,"printed",reported)
        assert (abs(reported-calculated)>D(".01"))==(i==1)
        assert abs(reported-D("70.67"))==D(delta)
        if i==1:
            assert " ".join(line.split()[:6])+" 70.65" in pages[6]
            assert sum(values)==D("423.92") and reported==D("70.67")
            # Six means of 2-place numbers have at most 0.005 input uncertainty.
            assert calculated+D(".005") < reported-D(".005")
            assert calculated+D(".01") < reported
            print("upper bound",calculated+D(".005"),"vs lower bound",reported-D(".005"))
    assert all(a<b for a,b in zip(means,means[1:]))
    assert (means[2]-means[1]).quantize(D(".001")) == D(".403")
    print("The increasing order of means is unaffected.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260937889.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
