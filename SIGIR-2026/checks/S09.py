# Personalized Deep Research: A User-Centric Framework, Dataset, and Hybrid Evaluation for Knowledge Discovery
# https://arxiv.org/pdf/2605.10530v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S09.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3df084959621be5a2bc34a1a470c7c4b0be73e33b91503a795852d8058fe7257'
with fitz.open(p) as pdf:
 assert len(pdf)==8
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 4, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'Substack [28]' in page(4) and 'Anonymous Authors' in page(4)
q=page(8).split('[28] ')[1].split('[29]')[0]
assert 'Author’s Name' in q and 'Title of the Article' in q and 'example.substack.com' in q
print(q)

# 补充核验 / Additional checks for the same source file.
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
    assert digest.hexdigest() == "3df084959621be5a2bc34a1a470c7c4b0be73e33b91503a795852d8058fe7257"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 8 and "arXiv:2605.10530v1" in pages[0]
    assert 'Huawei Technologies Ltd.' in pages[0]
    assert 'Substack [28] content from five prolific authors' in pages[3]
    ref = pages[7].split('[28] ',1)[1].split('[29]',1)[0].replace('- ','-')
    assert 'Author’s Name. 2025. Title of the Article.' in ref
    assert 'https://example.substack.com/p/article-title' in ref
    assert 'PRD (Ours)' in pages[4] and 'PDR achieves' in pages[4]
    assert 'PDR (Ours) maintains dominance' in pages[5]
    print(ref, 'Figure 5: PRD vs PDR')

if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S09.pdf')
