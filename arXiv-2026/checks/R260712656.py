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
    assert digest.hexdigest() == "55526e5597c1d9a95e571e73469707020c6b5e37bdb31ba14dfdc9f06a19e58d"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2607.12656v1" in pages[0]
    assert 'Yuxin Zhao Huawei Technologies' in pages[0]
    assert 'Ours-Fast and Ours-UltraFast reaching about 106' in pages[5]
    main = pages[6]
    assert 'high-rate point' in main and '2.5𝑒−5' in main
    assert 'Ours-Fast 0.816 27.32 0.228 7.03' in main and '538 2.14 208' in main
    assert 'Ours-Fast (high-rate) 0.815 27.32 0.228 7.23' in pages[15]
    block = pages[17].split('2.5e-5 ',1)[1]
    assert 'AVG 0.8155 27.32 0.2281 6.51 7.23 11.95 559 538 313 3.27 2.14' in block
    scenes = 'bicycle bonsai counter flowers garden kitchen room stump treehill'.split()
    fast = [D(block.split(scene+' ',1)[1].split()[4]) for scene in scenes]
    avg = sum(fast)/9
    assert sum(fast)==D('65.09') and avg.quantize(D('0.01'))==D('7.23')
    assert avg-D('0.005')>D('7.035')
    assert '744.70' in main and '744.70' in pages[15]
    print(fast,avg, 'compression ratios',D('744.70')/D('7.03'),D('744.70')/D('7.23'))

    # Manual readings were checked against the visible charts.
    t=pages[5]
    assert 'attribute of each Gaussian' in t and 'total number of groups' in t and '(23)' in t
    assert 'jointly as a single token' in t and 'sequence into 𝐺groups, each containing 𝑊Gaussians' in t
    assert '6.68 6.64 6.51' in pages[7] and 'no Position Embedding Linear-based Fourier-based' in pages[7]
    assert '6.68 to 6.51 MB' in pages[7]
    print('Linear and no-position reductions, MB:',D('6.64')-D('6.51'),D('6.68')-D('6.51'))
    assert 'Global Density = 2e-6 Distribution of LiDAR Point Cloud' in pages[12]
    assert 'Global Density = 1e-6 Distribution of Gaussian Point Cloud' in pages[12]
    assert 'Gaussian point cloud is calculated to be 2e-6' in pages[12]
    assert 'LiDAR point cloud’s density of 1e-6' in pages[12]
    assert 'Gray and David L. Neuhoff. 2002. Quantization.' in pages[8]
    assert '44, 6 (2002), 2325–2383' in pages[8]
    print('Reference [15]: 2002. Check issued/published-print in the linked Crossref record for 10.1109/18.720541.')
    if __debug__:
        import json
        link=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'N62'/'gray1998.json'
        if len(sys.argv)<=2:assert hashlib.sha256(link.read_bytes()).hexdigest()=='99f70ec7a276902c6bc270b072562c64911ec0fc36601f8f317a42a316101bf6'
        rec=json.loads(link.read_bytes())['message']
        assert rec['DOI'].lower()=='10.1109/18.720541' and (rec['volume'],rec['issue'],rec['page'])==('44','6','2325-2383')
        assert rec['published-print']['date-parts'][0][0]==rec['issued']['date-parts'][0][0]==1998
        assert rec['created']['date-parts'][0][0]==2002

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260712656.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
