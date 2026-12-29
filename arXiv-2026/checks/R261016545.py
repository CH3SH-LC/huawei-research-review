from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='b7333464830d6b37fe04db1dbe06e9532c876345b82785876af3a6cd2f9aafdb'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2610.16545v1' in pages[0]
    from decimal import Decimal as D
    assert 'Theory Lab, 2012 Labs, Huawei Technology Co. Ltd' in pages[0]
    for t in ['(0.80, 0.75) 63.73 1.51× 29.23','(0.80, 1.25) 73.37 1.31× 33.49','from 0.75 to 1.25 trades +5.1 dB PSNR for −0.20× speedup','each 0.0025 increment']:
        assert t in pages[7]
    assert D('33.49')-D('29.23')==D('4.26') and D('1.31')-D('1.51')==D('-.20')
    for t in ['0.0325 53.77 1.81×','0.0350 54.06 1.79×','0.0375 50.29 1.94×','0.0400 50.42 1.91×']:
        assert t in pages[13]
    assert D('1.79')-D('1.81')+D('.01')<0 and D('1.91')-D('1.94')+D('.01')<0
    print('Endpoint gain = 4.26 dB. Two threshold step changes = -0.02, -0.03.')


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261016545.pdf')
