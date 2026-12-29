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
    assert digest.hexdigest() == "34648f8d9f189468186479a9c9fd9e596ba048e829d36da64a1eefbd27cc1c36"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert '0.42%' in pages[12] and '1.07%' in pages[13]
    t=pages[11].split('PL RGRP Creativity')[1]
    rows=re.split(r'(× ×|✓ ×|× ✓|✓ ✓) ',t)
    assert rows[1:8:2]==['× ×','✓ ×','× ✓','✓ ✓']
    vals=[D(re.findall(r'\d+\.\d+',r)[5 if i==0 else 10]) for i,r in enumerate(rows[2:9:2])]
    a,b,c,d=vals
    print('Table 4',vals)
    for x,y in ((b,d),(c,d),(a,b),(b,c)):
        print('points and relative %',y-x,100*(y-x)/x)
    assert (d-b,d-c,b-a,c-b)==tuple(map(D,['1.49','.42','.45','1.07']))
    assert '4 57.70 54.70 22.00 83.63' in pages[10]
    assert '6 58.12 59.37 22.69 82.59' in pages[10]
    assert 'N = 4 to N = 6 yields noticeable gains' in pages[10] and 'Commonsense, and Human Fidelity' in pages[10]
    print('Human Fidelity',D('82.59')-D('83.63'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E065.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
