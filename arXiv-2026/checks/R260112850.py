from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='b144f25b92b263b0266c57d6cc59f4b97bcbc80f228e50bf0b4aa510e8ac8125'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2601.12850v1' in pages[0]
    assert 'Huawei Technologies Finland Oy' in pages[0]
    t = pages[8].replace('- ','')
    assert 'the main contributor to the detected counts in these measurements and simulations is the dark counts' in t
    assert 'closed shutter' in t and '120 and 20 nW/cm2 for 500 nm and 700 nm' in t
    c = pages[9].split('Figure 4:')[1].split('Figure 5:')[0]
    assert 'for 700 nm the mean photon counts are 62 and 60' in c
    assert '10000 binary frames with 1 µs' in c
    assert 'count of 2.6, with 265 (20) counts per second' in c
    print('Expected mean at stated dark rate', 265*10000/1e6)
    for n in (62,60):
        print(n, 'dark baseline as % of total',100*2.6/n)
        assert 2.65/(n-.5)<.05


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260112850.pdf')
