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
    assert digest.hexdigest() == "8f0543802502f63121ca0481a8b7df3edfe7aa5943a93f19bbe4e3da5e740a0f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 29 and "arXiv:2604.19702v2" in pages[0]
    assert 'Richard Shaw2' in pages[0] and '2 Huawei Noah’s Ark Lab, London, UK' in pages[0]
    t = pages[22].split('Avg. Rank↓')[1].split('Table 9:')[0]
    rows = [tuple(map(D,row)) for row in re.findall(r'(0\.\d+) (\d+\.\d+) (0\.\d+) (\d\.\d)\b',t)]
    assert len(rows) == 7 and 'obtaining the best average rank' in pages[22]
    def midrank(i, j):
        x = rows[i][j]
        ahead = sum(r[j]<x for r in rows)
        ties = sum(r[j]==x for r in rows)
        return 1+ahead+D(ties-1)/2
    sums = []
    for i,row in enumerate(rows):
        ranks = [midrank(i,j) for j in range(3)]
        mean = sum(ranks)/3
        assert (mean.quantize(D('.1'),rounding=ROUND_HALF_UP)==row[-1]) == (i!=6)
        possible = [D(n)/2 for n in range(6,43) if abs(D(n)/6-row[-1])<=D('.05')]
        assert len(possible)==1
        sums.extend(possible)
        print('row',i+1,'midranks',*ranks,'mean',mean,'printed',row[-1])
    assert ranks==[3,3,3] and mean == 3
    assert sum(sums)==83 and 3*sum(range(1,8))==84
    print('Implied sums:',*sums,'total',sum(sums),'required',84)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260419702.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
