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
    assert digest.hexdigest() == "08753577f8ec5b73065abedc586baba93e1bc4874c093afca54c48e3de568991"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2607.17473v1" in pages[0]
    assert 'Huawei Ireland Research Center' in pages[0] and 'ICTIR' in pages[0]
    labels = [(i+1, m.group()) for i,s in enumerate(pages) for m in re.finditer(r'Appendix\s+\?\?', s)]
    assert labels == [(7,'Appendix ??'), (8,'Appendix ??')]
    assert 'training cost of the method is introduced in Appendix ??' in pages[6]
    assert '(TAV) improved over 3% (See Appendix ??)' in pages[7]
    assert sum(s.count('Appendix') for s in pages) == 2
    assert 'doi:10.1145/' in pages[-1]
    print(labels)

    assert 'RAMP-FCN on TaobaoAd (left) and RAMP-PNN on CriteoPrivateAd (right)' in pages[8]
    assert 'best-performing PP configurations on each dataset as discussed in Table 4' in pages[8]
    rows = {}
    for name in ('FCN','PNN','FINAL'):
        m = re.search(r'PP-'+name+r' (0\.\d+) (\d+\.\d+) (0\.\d+) (\d+\.\d+)',pages[7])
        rows[name] = tuple(map(D,m.groups()))
    for idx,dataset,chosen,better in [(0,'TaobaoAd','FCN','PNN'),(2,'CriteoPrivateAd','PNN','FINAL')]:
        loss,auc=rows[chosen][idx:idx+2]
        alt,score=rows[better][idx:idx+2]
        assert loss-alt > D('.0001') and score-auc > D('.01')
        print(dataset,chosen,loss,auc,'beaten on both by',better,alt,score)
    assert 'FINAL [36]' in pages[1] and 'FINAL [61]' in pages[6]
    assert re.search(r'\[36\] Kelong Mao,.{1,160}FinalMLP:',pages[11])
    assert re.search(r'\[61\] Jieming Zhu,.{1,200}FINAL: Factorized Interaction Layer',pages[11])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260717473.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
