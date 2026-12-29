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
    assert digest.hexdigest() == "ebb29504b4eeeff18c2c2f182a4ca95f36180968706064ac9bc419cb738c306c"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 10 and "arXiv:2605.31057v1" in pages[0]
    assert 'Huawei Technologies France' in pages[0]
    assert 'LVSA backends are at parity with dense (within ±5% wall time)' in pages[4]
    for row in ('HV 1.5 1× 129 37.5 16.7 16.4','Wan 2.1 1.3B 1× 81 2.5 3.1 2.6','Wan 2.1 14B 1× 81 12.6 13.5 13.2'):
        assert row in pages[5]
        base,x,y=map(D,row.split()[-3:])
        e=D('.05')
        for u in ([x,y] if row.startswith('HV') else [x]):
            assert (u+e)/(base-e)<1-e or (u-e)/(base+e)>1+e
            print(row, 'elapsed time change (%)', 100*(u/base-1))
    assert 'within ±1 s at every ratio' in pages[7]
    assert '51.1 ± 4.2 1,145' in pages[7] and '51.1 ± 4.4 1,149' in pages[7]
    assert 1149-1145-1>1
    print('3x seconds difference',1149-1145)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260531057.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
