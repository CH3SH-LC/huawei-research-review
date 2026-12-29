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
    assert digest.hexdigest() == "c9971d543fa59b70ee1726fe2158561dbba8f2d12eeb8ae3d41eb6c1418e8a04"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 21 and "arXiv:2610.24791v3" in pages[0]
        for label in ("Yuhao Liu2", "Chong Hou Choi2", "Chenyang Lei2", "Rui Liu2", "2Huawei Research"):
            assert label in pages[0], label
    assert "Table 4: Ablation study on JAVEditBench" in pages[8]
    assert "cross-modal metrics (AQ, AVQ)" in pages[9]
    assert "Audio quality (AQ) is scored by UTMOSv2" in pages[16]
    assert "Audio-visual synchrony (AVS) is scored by SyncNet" in pages[16]
    assert "AV quality (AVQ) are judged by Qwen3-Omni" in pages[16]
    assert "AVS and AVQ show" in pages[17]
    assert "unimodal qualities (VQ, AQ)" in pages[17]
    # Same benchmark, same notation in the definition and both ablations.
    print("p.10 AQ within cross-modal metrics / p.18 AQ within unimodal qualities")
    def row(pair, values):
        assert pair+" "+values in pages[8], pair
        return list(map(D,values.split()))
    nominal = row("(2, 9)","0.0599 2.59 0.2975 4.42 4.48 3.85")
    for pair,values in [("(1, 1)","0.0589 2.48 0.2545 4.34 4.35 3.67"),
                        ("(2, 2)","0.0592 2.50 0.2607 4.39 4.41 3.80"),
                        ("(9, 9)","0.0592 2.48 0.2608 4.41 4.40 3.77")]:
        other=row(pair,values)
        assert all(ref>v for ref,v in zip(nominal,other))
        print("Drops versus (2,9) for",pair,"AQ, AVS, AVQ:",*(nominal[j]-other[j] for j in (1,2,5)))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261024791.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
