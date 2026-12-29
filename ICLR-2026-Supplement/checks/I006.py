# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/ae3e173398d6e43fea63cbcc16fbaa98-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I006.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='656e7d70985be059aa88e47cb84a67715b42feeef8dc302b81f5a33766b04d43'
with fitz.open(pdf) as doc:
    assert len(doc)==24
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 8, 18, 19]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I006 PDF verified')
assert 'Theorem 2' in p(8) and '(15)' in p(8) and '(18)' in p(18)
assert all('('+str(k)+')' in p(19) for k in (27,28,29))
q=F(1,2)
c=[F(1,2),0,F(1,8),-F(1,4)]
def t(k):return sum(c[j]*q**j for j in range(k+1))
d3=math.factorial(3)*c[3]
remainder=d3*q**3/math.factorial(3)
assert t(3)==t(1)==F(1,2) and t(2)==F(17,32)
assert t(3)-t(2)==remainder==-F(1,32)
assert abs(t(3)-t(2))>abs(t(3)-t(1))
print('absolute errors',abs(t(3)-t(1)),abs(t(3)-t(2)),'signed remainder',remainder)
print('coefficient columns at degree 2',len(c[:3]))

# 补充核查 / Additional checks for the same PDF.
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
    assert digest.hexdigest() == "656e7d70985be059aa88e47cb84a67715b42feeef8dc302b81f5a33766b04d43"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 24 and "Published as a conference paper at ICLR 2026" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    assert '321 customers from July 2016 to July 2019' in pages[19]
    assert 'Electricity 1 hour 26,304 321' in pages[19]
    assert 'every 1 hour from 2012 to 2014' in pages[19]
    assert 2014<2016
    print('Electricity: 2012–2014 versus July 2016 to July 2019')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "I006.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
