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
    assert digest.hexdigest() == "76b3480a55c60ccf548e88fa6e667ec66a0af348255d36e57313cc5fd1a66af0"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 33 and "arXiv:2608.21918v1" in pages[0]
    assert '2Huawei Foundation Model Department, Huawei Technologies Ltd.' in pages[0]
    s = pages[6]
    assert 'GPT5 Qwen3.6 Gemini3' in s
    assert '+45.4%/+12.3% on WorkBench/SWE-Bench under GPT5 versus +15.5%/+4.4% under Gemini3' in s
    base = list(map(D,s.split('Single E0 ')[1].split(' Hand-crafted')[0].split()))
    pairs = re.findall(r'(\d+\.\d)\(\+(\d+\.\d)\)', s.split('OptiMAS (Ours)')[1])
    assert len(base) == len(pairs) == 12
    gains = [D(score) - old for old, (score, _) in zip(base, pairs)]
    assert gains == [D(value) for _,value in pairs]
    assert gains[:3] == list(map(D,['45.4','18.9','21.2']))
    assert gains[9::2] == [D('12.3'), D('4.4')]
    assert gains[2]-D('.1') > gains[1]+D('.1') > D('15.5')
    print('WorkBench gains:',*gains[:3], 'pp. Gemini3 minus prose:',gains[2]-D('15.5'),'pp')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260821918.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
