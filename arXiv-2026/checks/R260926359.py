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
    assert digest.hexdigest() == "d2a2ff643a15b6239f2939192425f02576427ff34a1d0e26042b4347426ffdc8"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 14 and "arXiv:2609.26359v1" in pages[0]
    assert 'Fourier Research Center, Huawei Technologies, Paris' in pages[0]
    for txt in ('18, 14, 4','first two modes carry 4 bits per coordinate','72 bits for mode 1 and 55 bits for mode 2','total encoded sequence of 127 bits','The discrete mode bits are not counted'):
        assert txt in pages[9]
    for txt in ('25, 16, 8','4 bits encoded per each','coordinate in the first two modes','FEC encoded sequence of 125 bits'):
        assert txt in pages[10]
    def count(t,b):
        return t.bit_length()-1+(t-1)*b
    assert [count(t,4) for t in (18,14)]==[72,55] and 72+55==127
    total=sum(count(t,4) for t in (25,16))
    assert total==164 and 39*4>125
    assert sum(count(t,3) for t in (25,16))==125
    print('Printed total / implied total / difference (bits)',125,total,total-125)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260926359.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
