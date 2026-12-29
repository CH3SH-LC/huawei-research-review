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
    assert digest.hexdigest() == "0c0f4523cd4c4331fd3e45d7cbdf72c90596dbd5d5a586d8d42f3980a7e4f4ea"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 14 and "arXiv:2610.21250v1" in pages[0]
    assert '3Huawei Noah’s Ark Lab' in pages[0]
    assert 'All metrics are higher-is-better' in pages[6]
    assert 'First-6+Last-6) does not outperform Last-12' in pages[8].replace('- ','')
    table = pages[7].split('Table 4:',1)[1].split('Table 5:',1)[0]
    assert 'fixed Front-40%' in table and 'GenEval OCR Pick Aes HPS ImgR' in table
    def row(label):
        return list(map(D,table.split(label+' ',1)[1].split()[:6]))
    diffs=[x-y for x,y in zip(row('First-6+Last-6'),row('Last-12 (12–23)'))]
    assert diffs==list(map(D,['0.002','0','0.009','0.011','0.001','0.001']))
    assert sum(x>D('0.001') for x in diffs)==3
    print('First-6+Last-6 minus Last-12',diffs)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261021250.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
