from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2031c5714af56125d47a0bb6c7eec553592265b49bb881c2bab8c025add2effe'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2610.01533v1' in pages[0]
    import math
    from decimal import Decimal as D
    assert 'Huawei Ireland Research Centre' in pages[0]
    assert 'last interaction is used for testing' in pages[5]
    assert all(1/math.log2(r+1)<=1 for r in range(1,11))
    head='Beauty Sports Toys H@10 N@10 H@10 N@10 H@10 N@10'
    tail=pages[7].split(head)[1]
    values=list(map(D,re.findall(r'\b\d+\.\d{2}\b',tail)[:24]))
    assert len(values)==24
    rows=[values[j:j+6]for j in range(0,24,6)]
    gaps=[row[j+1]-row[j]for row in rows for j in (2,4)]
    assert all(row[0]>=row[1] for row in rows)
    assert min(gaps)==D('1.46')
    fixed=[rows[0][j] for j in [0,1,3,2,5,4]]
    ref=pages[8].split(head)[1].split('RQ-GAE Qwen ')[1]
    assert fixed==list(map(D,ref.split()[:6]))
    table3=pages[6].replace('†','')
    assert '2.28 3.75 1.45 1.92' in table3 and '4.22 6.51 2.76 3.50' in table3
    assert '6.87' in table3 and '3.74' in table3
    print('Table 5 by row:',rows)
    print('N minus H as printed:',gaps)
    print('With Sports and Toys columns exchanged, first row matches Table 7:',fixed)


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261001533.pdf')
