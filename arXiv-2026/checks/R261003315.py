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
    assert digest.hexdigest() == "2fa4be116b34aeaeaf26a95845275832406f3c7193a07ad5bb030d416c772608"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 6 and "arXiv:2610.03315v1" in pages[0]
    assert 'Huawei Ireland Research Center' in pages[0] and 'Huawei Shenzhen R&D Center' in pages[0]
    assert 'failure groups in detected samples (4)' in pages[3]
    assert 'AgentRx (GPT-5-mini) 97.7 (43/44) 40.2 (21/77) 45.4 (35/77)' in pages[4]
    assert 'Status Only) 56.8 (25/44) 45.6 (21/46)' in pages[4]
    x=D(2100)/77
    assert abs(x-D('40.2'))>D('0.1')
    print('AgentRx %',x,'gap from counts (pp)',D(2100)/46-x,'printed gap (pp)',D('45.6')-D('40.2'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261003315.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
