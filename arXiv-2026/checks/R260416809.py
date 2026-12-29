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
    assert digest.hexdigest() == "d953a99fe089253b3aac97c0040f61a4162d9415b92b1c5f85406991ad3cb3b1"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 50 and "arXiv:2604.16809v1" in pages[0]
    from fractions import Fraction as F
    assert 'RAMS Technologies Lab, Huawei' in pages[0] and 'flagship result' in pages[0]
    assert 'Pythagorean theorem' in pages[5]
    assert 'ηα ∈(0, 1)' in pages[6] and 'ρ⊥ t0/ρt0 ≤1/ √ 3 and 0 < αt0 < ρt0' in pages[6]
    assert '1 αt0ρt0 , 3 16∥ˆw∥2 ηα e2 (1 −kt0)' in pages[7]
    assert '8 ∥ˆw∥2 < η ∥wt0∥2 ≤Ct0' in pages[7]
    assert '8 ∥ˆw∥2 < η ∥wt0∥2 ≤C' in pages[20] and 'ηα e2 (1 −αt0/ρt0)' in pages[21]
    assert 'assumptions of item (2) in Theorem 2 hold' in pages[24]
    # Compare the stacked fractions with the printed pages before using the flattened text.
    # H/rho^2 = 1 + (rho_perp/rho)^2. The first cap gives k*u <= A.
    A=1+F(1,3)
    # The second cap gives (1-k)*u <= 3*s/(16*e^2) < B because 0<s<1<e^2.
    B=F(3,16)
    # Adding the two removes k. This is a universal bound, not a numerical search.
    assert A+B==F(73,48)<8
    print('u <',A+B,'inconsistent with u > 8')
    k_max=A/8
    assert k_max==F(1,6)
    assert B/(1-k_max)==F(9,40)<8
    print('If u > 8, then k <',k_max,'and u <',B/(1-k_max))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260416809.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
