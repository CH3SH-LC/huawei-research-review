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
    assert digest.hexdigest() == "624c2172c9a84484472fefff361fce7d2939ad7a9f3e611554f86efea2ce5e32"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 16 and "arXiv:2605.31002v1" in pages[0]
    assert '2012 Labs, Huawei Technologies' in pages[0]
    assert 'Table 2 summarizes the value distribution for 12 synthetic DAPs' in pages[9]
    table=pages[10].split('Table 2:')[0].split('others')[-1]
    chunks=re.split(r'(?<=%) ',table.strip())
    assert len(chunks)==24
    k=0
    pairs=[]
    for row in chunks[::3]:
        match=re.match(r'(?:(32|64) )?([0-9.]+) × 10([45]) ',row)
        assert match
        if match[1]: k=int(match[1])
        pairs.append((k,int(D(match[2])*10**int(match[3]))))
    assert pairs==[(32,x*10000) for x in (1,2,4,8)]+[(64,x*10000) for x in (2,4,8,16)]
    print('K, N',pairs, 'settings',len(set(pairs)))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260531002.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
