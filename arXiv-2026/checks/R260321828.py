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
    assert digest.hexdigest() == "373388fe7e3891c7e1d7a514ed989565b17cdc879f23e9bc37e8165ca4cef51f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 26 and "arXiv:2603.21828v1" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    assert '321 customers from July 2016 to July 2019' in pages[19]
    assert 'Electricity 1 hour 26,304 321' in pages[19]
    assert 'every 1 hour from 2012 to 2014' in pages[19]
    assert 2014<2016
    print('Electricity: 2012–2014 versus July 2016 to July 2019')
    assert 'Full and MAE results are available in Appendix E' in pages[8]
    assert 'Moment (2024) Timer (2024)' in pages[8] and 'Timer (2024) Moment (2024)' in pages[22]
    assert 'GPT4TS, AutoTimes, UniTime' in pages[7] and 'Moment, Chronos, Timer' in pages[7]
    assert 'CALF (2025)' in pages[8] and 'TTM (2024)' in pages[8]
    a=pages[8].split('Plugin',1)[1]
    b=pages[22].split('Metric',1)[1]
    groups=re.findall(r'(\S+) 96 \d+\.\d{3}',b)
    assert len(groups)==10
    same,cross=[],[]
    for name in groups:
        row=list(map(D,a.split(name+' ',1)[1].split()[:12]))[6:10]
        block=b.split(name+' ',1)[1].split()[:52]
        assert block[::13]==['96','192','336','720']
        avg=[sum(map(D,block[j::13]))/4 for j in [1,3,5,7]]
        same.extend(abs(x-y)for x,y in zip(row,avg[2:]+avg[:2]))
        cross.extend(abs(x-y)for x,y in zip(row,avg))
        print(name,'Table 1 Moment, Timer',row,'Table 7 Timer, Moment',avg)
    assert len(same)==40 and min(same)==D('0.00225') and max(cross)==D('0.00050')
    assert '|Q∗ t −Qt| = F(K+1)(ξ)' in pages[7] and '(16)' in pages[7]
    assert '|F(q) −Qt| = F(K+1)(ξ)' in pages[18]
    q=.5
    assert abs((.5-q*q)-.5)==.25 and -2*q*q/2==-.25
    print('Theorem 2: absolute error +0.25, signed remainder -0.25')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260321828.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
