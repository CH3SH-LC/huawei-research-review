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
    assert digest.hexdigest() == "0b75012c1327f40c72e2039985ac49057ef37e5a1c3630ae2d2deb38a8f21746"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2609.27572v1" in pages[0]
    from math import log, isclose
    assert '3Huawei Noah’s Ark Lab' in pages[0]
    assert pages[4].index('Corollary prompt evolution')<pages[4].index('Parameter coupling')
    assert 'Prompt Smoothness' in pages[5] and 'Gt ≤2Lδ' in pages[5]
    assert 'This synchronization ensures' in pages[14] and 'is identical to that of the policy model' in pages[14]
    assert 'two reward reasoning distributions' in pages[15] and '(34)' in pages[15]
    def kl(x,y):
        return sum(a*log(a/b) for a,b in zip(x,y))
    policy=(.75,.25)
    def reward(c):
        return (.25,.75)
    L,delta=.01,2
    old,new=0,0
    assert kl(reward(old),reward(new))==0
    actual=kl(reward(new),policy)
    assert actual>L*abs(old-new)
    gap=actual+kl(policy,reward(new))
    assert isclose(gap,log(3)) and gap>2*L*delta
    print('Eq. (34)',actual,L*abs(old-new),'Eq. (11)',gap,2*L*delta)
    assert 'each source benchmark is split into training and test sets with a 9:1 ratio' in pages[6]
    assert 'GSM8K 7,473 1,319' in pages[7]
    assert 1319>(7473+1319)/10+1
    refs = re.findall(r'Zhihong Shao,.{1,254}?2402\.03300, 2024([ab])\.',pages[11])
    assert refs==['a','b']
    a,b=pages[11].split('Zhihong Shao,')[1:3]
    assert a.split('2024a.')[0]==b.split('2024b.')[0]
    print('GSM8K test %',131900/(7473+1319),'duplicate refs',refs)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260927572.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
