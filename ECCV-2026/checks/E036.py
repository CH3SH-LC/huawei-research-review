"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "305f44f74480366b00698a2c97f970c9e09ad1234a76ac8243bfe445421d6130"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    t = pages[12].split("Table 5:")[1]
    t = re.sub(r"[↑↓]\s*\d+\.\d{2}","",t)
    data = []
    for tag in ("D1: Event ","D2: Event + Nature ","D3: Full (Event + Nature + Emotion) "):
        data.append(list(map(D,t.split(tag)[1].split()[:8])))
    for j,coeff in enumerate(("-1.48 -1 0.26","-1 1 2")):
        weights = list(map(D,coeff.split()))
        rows = [r[j::2] for r in data]
        means = [sum(r[:3])/3 for r in rows]
        print("15%" if j==0 else "50%", rows, "means",means)
        print("D3 minus D2, printed and recomputed",rows[2][3]-rows[1][3],means[2]-means[1])
        for k in (0,2):
            assert abs(means[k]-rows[k][3])<=D("0.01")
        assert abs(means[1]-rows[1][3])>D("0.01")
        # For fixed perspective weights, a linear combination of rows has the same weights.
        diff = [sum(x*w for x,w in zip(col,weights)) for col in zip(*rows)]
        bound = D("0.005")*sum(map(abs,weights))
        print("Row coefficients, combined values and error bound",weights,diff,bound)
        assert min(diff[:3])-bound>diff[-1]+bound

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E036.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
