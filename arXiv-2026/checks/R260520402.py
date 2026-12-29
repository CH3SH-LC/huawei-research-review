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
    assert digest.hexdigest() == "75a0f1f4116b0e14ce7a06d5e3038d66ed62f91e27138f9bb66f8bcc519d70f5"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 23 and "arXiv:2605.20402v3" in pages[0]
    assert 'Huawei Canada' in pages[0]
    assert 'The three corrections compose' in pages[7] and 'versus +2.3 pp combined' in pages[7]
    assert 'MXFP4 baseline 88.8' in pages[8] and '+MBS+OF ✓ ✓ 91.1' in pages[8]
    assert '+AQN+MBS+OF ✓ ✓ ✓ 92.49' in pages[8]
    assert 'GSM8K final (%) GSM8K peak (%) 0.5 (default) 91.58 92.49' in pages[14]
    for x in ['91.1','91.58','92.49']:
        gain=D(x)-D('88.8')
        print(x,gain)
        if x=='91.1':assert gain==D('2.3')
        else:assert gain-D('.055')>D('2.35')
    assert 'All three models' in pages[2]
    assert 'Qwen2.5-3B 1.725' in pages[2] and 'Qwen3-30B-A3B-Base 1.726' in pages[2]
    assert 'evaluate on two architectures' in pages[6]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260520402.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
