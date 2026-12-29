from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='961f07147d49a98a1dda9f29432fbc60ef38e6ac9463cbb846fc674943793b26'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2603.17823v1' in pages[0]
    assert 'Huawei Technologies Ltd.' in pages[0] and 'Function Modules' in pages[0]
    assert 'normalized by z-score' in pages[2]
    assert 'standard deviation σAi' in pages[9] and 'Ai,j −σAi σAi , (7)' in pages[9]
    x=[2,4]
    mu=sum(x)/len(x)
    sd=(sum((v-mu)**2 for v in x)/len(x))**0.5
    printed=[(v-sd)/sd for v in x]
    centered=[(v-mu)/sd for v in x]
    assert printed==[1,3] and centered==[-1,1]
    print('Printed and centered:',printed,centered)
    blocks=re.findall(r'Second, functions demanding complex reasoning.*?archi- tecture\.',pages[11])
    assert len(blocks)==2 and blocks[0].replace('Role-Playing,','Role-Playing')==blocks[1]
    print('Repeated paragraph:',len(blocks))


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260317823.pdf')
