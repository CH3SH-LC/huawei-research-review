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
    assert digest.hexdigest() == "3da1d583d1eb3794731f7c3265424b99e8dd1654c1f0331c97b0405c91b0e374"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==18 and 'Huawei' in pages[0]
    s=pages[10]
    assert '63.84% mIoU vs. 51.87% mIoU' in s
    assert 'LangSplatV2 [16] 51.80 74.70' in s and 'LESV (ours) 63.40 88.73' in s
    assert all(x in pages[11] for x in ('LaGa [4] 32.50','Dr.Splat [11] 31.66','LESV (ours) 53.22'))
    assert '21.56%' in pages[12] and '21.56% mIoU over the leading' in pages[14]
    print('ramen text/table',D('63.84')-D('51.87'),D('63.40')-D('51.80'))
    print('19-class vs Dr.Splat, LaGa',D('53.22')-D('31.66'),D('53.22')-D('32.50'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E081.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
