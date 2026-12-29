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
    assert digest.hexdigest() == "3bd7ddcfee1360a662d649abc1a9a1866016f4b7cc59d9baca281850b7e6db13"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 34 and "arXiv:2606.28226v1" in pages[0]
    assert '2 Central Media Technology Institute, Huawei' in pages[0]
    assert 'one-step baseline (our main setting)' in pages[24]
    table = pages[25].split('Table 10:',1)[1]
    assert 'trained for 500k iterations' in table and 'unrolled with 50 NFEs' in table
    assert 'Ours(250k) Ours(500k)' in table
    result = table.split('50 31.64',1)[1].split('100 31.14',1)[0].split()[-4:]
    assert '50 sampling steps' in pages[11]
    for count,vals in [('250k 144',result[:2]),('500k 289',result[2:])]:
        cells = pages[11].split('DEFAR SiT-B/4 131M '+count+' ',1)[1].split()
        assert vals==[cells[i].split('/')[-1] for i in (0,2)]
        print(count,vals)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260628226.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
