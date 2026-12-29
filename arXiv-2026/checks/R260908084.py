from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='d2fe93b634c3a63bc527ef30fca8f72d770450672bb0ec4854c167f4d822ed08'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2609.08084v1' in pages[0]
    assert 'HUAWEI Bayer Lab' in pages[0]
    t=pages[5]
    assert 'remaining results are taken from the PPD paper' in t
    assert 'Pixel-perfect depth with semantics-prompted diffusion transformers' in pages[13]
    labels=['MoGe (CVPR','MoGe-2 (NeurIPS','𝜋3† (ICLR','DepthMaster (TCSVT']
    starts=['3.1 98.3 7.2 95.1','3.1 98.4 6.9 89.9','2.9 98.7 5.9 96.7','4.8 97.0 9.1 91.1']
    for label,start in zip(labels,starts):
        assert start in t.split(label,1)[1][:120]
        print(label,start)
    source=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources'/'R260908084'/'PPD-NeurIPS2025.pdf'
    assert hashlib.sha256(source.read_bytes()).hexdigest()=='1936e0a38c9bcc8dd0391b554c5beb68ff0b0d8a6e3fdfd60ebad6daffa0ed36'
    with fitz.open(source) as doc:
        ppd=[' '.join(p.get_text().split()) for p in doc]
    tbl=ppd[7].split('Model architecture details.')[0]
    assert 'Table 1: Zero-shot relative depth estimation' in tbl
    assert 'DiverseDepth' in tbl and 'Ours (1024)' in tbl
    assert all(x not in tbl.lower() for x in ['moge','depthmaster','π3','𝜋3'])
    for seq in ['4.3 97.4 8.0 93.1','4.1 97.7 7.0 95.5']:
        assert seq in tbl and seq in t
    for seq in starts:
        assert all(seq not in p for p in ppd)
    print('Checked the official PPD PDF. Review its Table 1 and Tables 2–7 visually.')


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260908084.pdf')
