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
    assert digest.hexdigest() == "9c05afc1fdfa2cd47ba3c5db195c9eafd6118e46821c5b27f8395036b79e180c"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 33 and "arXiv:2605.17137v1" in pages[0]
    assert 'Huawei Technologies Canada' in pages[0]
    assert '10 instances of length 1k and 10 instances of length 5k' in pages[8]
    p = pages[9]
    assert '100 instances of each family' in p
    assert 'MCTS-AHD achieves the best objective' in p
    assert 'ReEvo attains the best objective' in p
    assert 'OBP-1k OBP-5k' in p and 'Uncorrelated Weakly Corr. Strongly Corr.' in p
    names = ['FunSearch','EoH','ReEvo','MCTS-AHD','LHS (Ours)']
    for part,n,choose,winners in [(p.split('Table 3.')[0],2,min,[3,4]),
                                  (p.split('Strongly Corr.')[1].split('Table 4.')[0],3,max,[2,4,4])]:
        assert ('Obj. (↓)' if n == 2 else 'Obj. (↑)') in part
        rows = []
        for name in names:
            data = re.findall(r'(\d+\.\d+) ± (\d+\.\d+) (\d+\.\d+)',part.split(name,1)[1])[:n]
            assert len(data)==n
            rows.append([D(a) for a,sd,t in data])
            if n == 2 and name in names[-2:]:
                assert D(data[1][2]) == D('8.67' if name==names[3] else '18.97')
        assert all(col[t]==choose(col) for col,t in zip(zip(*rows),winners))
        if n==3:
            assert rows[0][2]==rows[4][2]
        diff = (sum(rows[4])-sum(rows[3 if n==2 else 2]))/n
        assert diff.quantize(D('.01')) == D('-5.91' if n==2 else '2.30')
        print([names[t] for t in winners], 'LHS minus stated winner, equal weights',diff)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260517137.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
