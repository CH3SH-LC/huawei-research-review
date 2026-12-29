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
    assert digest.hexdigest() == "662004e58c6b1ae9f6e72885db1987267d928e3a6229e35a514b850366725f89"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    assert '82.18 to 88.37' in pages[0] and '82.18 to 88.37' in pages[1]
    assert 'new SOTA scores in Spatial' in pages[7] and '3D Spatial (88.60)' in pages[8]
    s = pages[7]
    show = D(s.split('Show-O2 ')[1].split()[0])
    rows = s.split('Bagel 77.98')[1].split('Table 1:')[0]
    a,b,c,d=[D(v.split()[-1]) for v in re.split(r'\+SRUM |Bagel\(CoT\) ',rows)]
    score = D(rows.split('+SRUM ')[-1].split()[0])
    print('3D Spatial, standard, CoT, cross-mode, baseline gap',score-show,b-a,d-c,d-a,c-a)
    assert score-show==D('-.01') and b-a==D('4.37') and d-c==D('3.91')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E078.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
