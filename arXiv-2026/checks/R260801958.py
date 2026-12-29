from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='a1c305f01356f6d478b3b0167b85710c5ec5e3d818d1ba8639f5f296c02547d9'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2608.01958v2' in pages[0]
    assert 'Central Media Technology Institute, Huawei' in pages[0]
    t=pages[3]
    assert 'Exclude NeRF-based methods [14,18,19]' in t
    assert 'ranks second on Coffee Martini (29.98)' in t
    rows=re.findall(r'(?:\[(\d+)\]|(Ours)) (?:\d{2}\.\d{2} ){3}(\d{2}\.\d{2})',t)
    scores={idx or label:float(value) for idx,label,value in rows}
    assert len(scores)==12 and scores['Ours']==29.98
    kept={k:v for k,v in scores.items()if k not in {'14','18','19'}}
    assert sorted(kept,key=kept.get,reverse=True)[:2]==['Ours','17'] and kept['17']==28.86
    assert sorted(scores,key=scores.get,reverse=True)[:3]==['19','18','Ours']
    print('PSNR, Coffee Martini:',scores,'rank 1 (caption), rank 3 (all)')


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260801958.pdf')
