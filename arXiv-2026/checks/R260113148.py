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
    assert digest.hexdigest() == "169f555c5c96bd8af6302f6a573eadc37c03561725a71a13bc36923c0e87fff0"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 21 and "arXiv:2601.13148v1" in pages[0]
    assert 'Huawei, London, UK' in pages[0]
    assert 'lowest Sync-C' in pages[12] and 'Sync-E ↓ Sync-C ↑' in pages[15]
    t=pages[15].split('Test Audio A')[1].split('7.37 0 7.37')[1]
    values=[D(x)for x in re.findall(r'\b\d{1,2}\.\d{3}\b',t)[:40]]
    assert len(values)==40
    for i in (0,4):
        err,c=values[i::8],values[i+1::8]
        assert err[-1]==min(err) and c[-1]==sorted(c)[-2]
        print('Sync-E, Sync-C:',err,c)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260113148.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
