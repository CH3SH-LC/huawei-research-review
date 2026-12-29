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
    assert digest.hexdigest() == "6ca002ba2c3651a16448729d96bff18bae20133252544e90dcd9a550bce464b0"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 6 and "arXiv:2609.07838v2" in pages[0]
    assert 'Huawei Heisenberg Research Center' in pages[0]
    assert 'cloud compute from 8.8 to 2.3 TFLOPs' in pages[3]
    assert '0.83 TFLOPs (vision encoder only' in pages[3] and 'fully offloaded to the cloud server' in pages[3]
    assert 'air-interface targets [?], [1]' in pages[3]
    assert 'cloud compute by 3.8×' in pages[5]
    assert 'VLM System Total' in pages[4]
    assert 'OpenVLA-OFT 0.83 22.6 7.97 32.2 8.80 54.8 ComVLA 0.83 22.6 1.46 20.1 2.29 42.7' in pages[4]
    assert 83+797==880 and 83+146==229
    assert round(880/229,1)==3.8 and round(797/146,2)==5.46
    print('System ratio, VLM ratio, reduction of total (%)',880/229,797/146,100*(1-229/880))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260907838.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
