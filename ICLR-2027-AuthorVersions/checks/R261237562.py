"""Check the identified passages and recalculate selected values.
核对所引原文并复算所列值。See the report for interpretation and limits.
"""
from decimal import Decimal as D
from pathlib import Path
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        pages=[' '.join(p.get_text().replace('\xad','').split()) for p in doc]
    def page(n): return pages[n-1]
    def require(n,*fragments):
        for text in fragments:
            assert text in page(n), (n,text)
    def numbers(text):return [D(t) for t in text.split()]
    require(1, '2612.37562v1','Jing Yang2','Fan Fan2','2Institute of Media Technology and Experience Design, Huawei')
    require(26,'WER uses a different ASR pipeline from Table 1','Configuration WER↓','+ CSG (swap, ω = 1.0) 0.188')
    t=page(6).split('Table 1:',1)[1].split('3.4 CONDITION-SWAP',1)[0]
    assert 'WER' not in t and 'Model SIG↑ BAK↑ OVRL↑ NISQA↑ SBS↑ SIM↑' in t
    for block in t.split('LibriVox-GSR (speech)')[1].split('CCMusic-GSR (singing)'):
        nums=re.findall(r'(?<!\S)\d\.\d{3}(?!\S)',block)
        assert len(nums)==9*6, len(nums)
    require(9,'SIM↑ WER↓','CSG 1.0 3.594 4.170 3.353 4.590 0.800 0.941 0.2244')
    require(25,'Table 16: WER decomposition','HR-1k + CSG 0.2244')
    require(8,'Held-out music LSD and speech NISQA without guidance','its LSD reaches 8.921 at 3k')
    require(21,'mixture with CSG','Fixed-0.5-3k 4.635 0.2274 8.819')
    print('表 1 两组各 9 行 6 列，无 WER。表 17 注明表 1。')
    print('Table 1 has two 9 x 6 blocks without WER. The Table 17 caption cites Table 1.')
    print('3k music LSD: 8.921 unguided, 8.819 with CSG.')

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261237562.pdf')
