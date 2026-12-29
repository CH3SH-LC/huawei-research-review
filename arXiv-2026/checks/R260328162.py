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
    assert digest.hexdigest() == "b35187c60d91a3ea2cb9f625606683663c67a8febf07fb0b596de8a77571ed70"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 21 and "arXiv:2603.28162v1" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    text=pages[6].split('For synthesized datasets,',1)[1].split('For the real dataset',1)[0].replace('- ','')
    assert 'three representative' in text
    for model in ['DeOldify','DDColor','CtrlColor','FLUX-Kontext']:
        assert model in text
    assert re.findall(r'\[(\d+)\]',text)==['2','19','27','24']
    print('Four listed comparisons')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260328162.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
