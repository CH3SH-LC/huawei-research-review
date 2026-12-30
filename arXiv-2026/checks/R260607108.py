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
    assert digest.hexdigest() == "69aec1cf0caffbb2195d696dcddeace00d34059673d018e527d07eab8850e8d0"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 47 and "arXiv:2606.07108v2" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    t=pages[6]
    assert 'Table 1, Table 4, Table 2' in t and '52.5%' in t and '6.7% absolute' in t
    t=t.split('Table 2.',1)[1].split('Qwen3-14B Baseline',1)
    t='Qwen3-14B Baseline'.join(t)
    pairs=[]
    for b,o in re.findall(r'Baseline ([0-9. ]+)Ours ((?:[0-9.+%() -]+))',t):
        v=list(map(D,b.split()[1::2]))
        w=list(map(D,re.findall(r'\) (\d+) \( -',o)))
        if len(v)==len(w)==5: pairs.extend(zip(v,w))
    assert len(pairs)==20 and (D(1295),D(619)) in pairs
    savings=[100*(1-y/x) for x,y in pairs]
    upper=max(100*(1-(y-D('.5'))/(x+D('.5'))) for x,y in pairs)
    assert min(savings)>0 and upper<D('52.27')
    print('maximum saving (%)',max(savings),'upper',upper)
    assert '40.0 14504' in pages[7] and '53.3 11876' in pages[7]
    print('Including Table 4, AIME2024 gain (pp)',D('53.3')-40)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260607108.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
