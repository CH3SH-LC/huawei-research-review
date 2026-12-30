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
    assert digest.hexdigest() == "11360a0d69ae3e3d3cecf2982f030ab5cba13409ea93674f8fa57ebd08a1f764"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 62 and "arXiv:2607.01147v1" in pages[0]
    assert 'Huawei Noah’s Ark, UK' in pages[0]
    assert 'every minority class rises to at least 14%' in pages[57]
    assert 'Latino 18% 9% 11% 14%' in pages[58]
    print('SDXL gaps to target (pp)',abs(18-20),abs(9-20))
    block=pages[10].split('CEO ',1)[1].split('Avg.',1)[0]
    data=list(map(D,re.findall(r'\b0\.\d{3}',block)))
    assert len(data)==56 and '0.244 0.167 0.051' in pages[10]
    tei=data[5::7]
    gap=sum(abs(x-D('.5')) for x in tei)/8
    print('TEI',*tei,'mean gap',gap)
    assert gap==D('.16275') and gap+D('.0005')<D('.1665')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260701147.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
