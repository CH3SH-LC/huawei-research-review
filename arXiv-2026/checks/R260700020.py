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
    assert digest.hexdigest() == "524409d0da74c7e2578e278410d2991696788f3885c30a8ed6cde2ac302e76c2"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 22 and "arXiv:2607.00020v1" in pages[0]
    assert '2Huawei, Noah’s Ark Lab, United Kingdom' in pages[0]
    t2 = pages[4].split('Table 3:')[0]
    t7 = pages[12].split('Prompt override')[0]
    contexts = dict(re.findall(r'(T\d) (.*?)(?= T\d |$)', t2))
    assert len(contexts) == 10
    assert contexts['T2'] == 'In the top drawer of the wooden cabinet'
    assert contexts['T4'] == 'Next to the plate'
    assert contexts['T8'] == 'On the stove'
    rows = re.findall(r'(T\d) Remove [^.]+? from the ([\w-]+) task', t7)
    assert rows == [('T4', 'drawer'), ('T8', 'next-to-plate')]
    for task, scene in rows:
        matches = [k for k, desc in contexts.items() if scene.replace('next-to-plate', 'next to the plate') in desc.lower()]
        assert matches == [{'T4':'T2', 'T8':'T4'}[task]]
        print('Table 7', task, scene, '=> Table 2', matches[0], 'by scene, versus', contexts[task], 'by ID')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260700020.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
