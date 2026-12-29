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
    assert digest.hexdigest() == "9e86f990315a474a67b7c8a68887e2abefc8e3e9cdb8fc9e6549c0dba6c26e09"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 29 and "arXiv:2601.21968v2" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    assert 'Bold EM entries match the strongest 7B-teacher configuration from Table 1' in pages[25]
    assert 'τtr = 10' in pages[25]
    def nums(s):
        return [D(x) for x in re.findall(r'\d+\.\d{2}',s)]
    a = [nums(v)[:9] for v in re.split(r'OVD†? \(τtr=5, τte=\d+\) ',pages[6])[1:]]
    block = pages[26].split('SFT teacher: Qwen2.5-7B-Base ')[1].split('SFT teacher: Qwen2.5-14B-Base')[0]
    b = [nums(v)[::2] for v in re.split(r'7B (?:0|5|10) ',block)[1:]]
    assert len(a) == len(b) == 3 and all(len(row)==9 for row in a+b)
    for x,y in zip(zip(*a),zip(*b)):
        print('Table 1 / 12 maxima',max(x),max(y))
        assert max(x) != max(y)
    assert a[2][-1] == D('41.09') and b[2][-1] == D('43.96')
    assert [max(range(3),key=lambda j:b[j][i]) for i in [0,2,8]] == [0,1,2]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260121968.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
