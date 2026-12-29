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
    assert digest.hexdigest() == "4d420a6dc7a52f3b9fe842308ea0476ed4dc3540fc0687871631f39965c5df39"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 28 and "arXiv:2609.05576v1" in pages[0]
    assert "Huawei Technologies" in pages[0]
    for p,markers in [(6,["standard deviation over three runs", "three independent runs for each benchmark"]),
                      (22,["8 independent runs per model", "standard deviation across evaluation runs", "PinchBench and Claw-Eval"]),
                      (24,["eight independent rollouts"])]:
        for marker in markers:
            assert marker in pages[p-1],marker
            print(p,marker)
    print("Compare the two evaluation statements separately from training-data calibration.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260905576.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
