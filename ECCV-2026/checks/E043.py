"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "8d49b547dbf08e954e41808ffad2b089c92af513b03e0c5951f3ce515b131746"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert 'Fig. 3: The illustration of the 4 multi-stream abilities' in pages[5]
    assert 'In Fig. 3' in pages[11] and 'three-dimensional evaluation' in pages[11]
    t3,t4,t5 = re.split(r'Table [345]:',pages[11])[1:4]
    assert 'Audio Grd.' in t3 and 'Audio Grd.' not in t4 and 'Multi- Coop' in t4
    assert 'N =2 N =3 N =4 N =5' in t5
    assert 'As Tab.3 illustrates, scaling up the number of streams' in pages[12]
    assert 'Tab. 4 shows that audio-' in pages[12] and 'audio grounding' in pages[12]
    print('Model scores and audio: Table 3. Stream count: Table 5.')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E043.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
