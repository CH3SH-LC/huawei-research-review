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
    assert digest.hexdigest() == "08753577f8ec5b73065abedc586baba93e1bc4874c093afca54c48e3de568991"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2607.17473v1" in pages[0]
    assert 'Huawei Ireland Research Center' in pages[0] and 'ICTIR' in pages[0]
    labels = [(i+1, m.group()) for i,s in enumerate(pages) for m in re.finditer(r'Appendix\s+\?\?', s)]
    assert labels == [(7,'Appendix ??'), (8,'Appendix ??')]
    assert 'training cost of the method is introduced in Appendix ??' in pages[6]
    assert '(TAV) improved over 3% (See Appendix ??)' in pages[7]
    assert sum(s.count('Appendix') for s in pages) == 2
    assert 'doi:10.1145/' in pages[-1]
    print(labels)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260717473.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
