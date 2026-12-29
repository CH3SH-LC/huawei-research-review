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
    assert digest.hexdigest() == "249363291de8bc4034f4b24b39d2796a693c8eec3e26d07da2a9e3a7e7f84c58"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 10 and "arXiv:2609.04947v2" in pages[0]
    assert 'Huawei Technologies Ltd. Beijing, China' in pages[0]
    assert 'Average Thinking Length (Tokens)' in pages[5] and '4B model, we fix' in pages[5]
    assert 'Qwen3-VL-8B-Thinking' in pages[6] and 'MMMU_dev_val' in pages[6]
    assert '52.88 1087.0 37.41%' in pages[6] and '53.90 1036.0 35.65%' in pages[6]
    assert 'Easy 1692 642 630 683 Medium 2934 1110 1083 1210 Hard 4799 2081 1966 2191' in pages[7]
    def contrast(x,y):
        return 100*x-108*y
    groups=[contrast(*v) for v in ((642,630),(1110,1083),(2081,1966))]
    total=contrast(1087,1036)
    assert groups==[-3840,-5964,-4228] and total==-3188
    upper=max(groups)+208*D('.5')
    lower=total-208*D('.05')
    assert upper<lower
    print('Group contrasts / overall',groups,total,'group upper / overall lower',upper,lower)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260904947.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
