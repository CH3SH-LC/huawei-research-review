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
    assert digest.hexdigest() == "85a1690ef6c82c7073ae5549978bf4f7b7a5337e6ca94c07bb078377c529804f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 35 and "arXiv:2602.01308v2" in pages[0]
    assert '5 Huawei' in pages[0]
    p = pages[8]
    assert 'four downstream tasks using BERT-base trained for 100k steps' in p
    names = 'CoLA SST-2 MRPC MNLI QNLI RTE'
    assert names in p and len(names.split())==6
    t = p.split(names)[1].split('70k steps')[0]
    rows = t.split('100k steps')[1:]
    assert len(rows)==4 and all(row.count('%')==6 for row in rows)
    print('Text: four. 100k-step rows:', [row.count('%') for row in rows])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260201308.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
