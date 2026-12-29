from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='d167c0fcf2185b66885523d6061b3ab1287a05df47a73f2ae02776f8911e108d'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2607.26910v1' in pages[0]
    assert 'Huawei Dresden Research Center' in pages[0]
    assert '3DGS Density 450 SDF (ours) 10' in pages[9]
    assert '25 s vs. 450 s per scene, Table B.2' in pages[16]
    print('SDF runtime ratios:',450/10,450/25)


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260726910.pdf')
