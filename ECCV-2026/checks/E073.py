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
    assert digest.hexdigest() == "be4faf2c86115bf1a4144356cb49e72ba1419ef15a8a177cb7f9344e1091c571"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    row='2.96 2.60 3.09 2.24 3.09 2.52 2.72 2.87 2.96'
    assert 'CoMM-Minigpt-5 [7] ✓ '+row in pages[10]
    a=list(map(D,row.split()))
    # ICLR 2025, Table 5, Holistic. Optional second input is that PDF.
    b='2.961 2.602 3.085 2.237 3.090 2.523 2.720 2.874 4.557'
    if __name__=='__main__':
        with fitz.open(sys.argv[2] if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'related'/'E073-ICLR2025.pdf') as doc:
            assert 'CoMM-Minigpt-5 '+b in ' '.join(doc[7].get_text().split())
    source=list(map(D,b.split()))
    assert sum(source[1:])/8==source[0]
    assert [v.quantize(D('.01'),rounding=ROUND_HALF_UP) for v in source[:-1]]==a[:-1]
    assert a[-1]-sum(a[:-1])/8>D('.01')
    assert '2.91 4.29 2.79' in pages[10] and a[-2]<D('4.29') and source[-1]>D('4.292')
    print('ECCV eight-task mean, AVG, benchmark VQA',sum(a[:-1])/8,a[-1],source[-1])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E073.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
