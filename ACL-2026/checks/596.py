# 2026.findings-acl.40 | PDF pp. 1/6/14/15
# https://aclanthology.org/2026.findings-acl.40.pdf
if not __debug__: raise RuntimeError("Run without -O")
from pathlib import Path
import json,re,hashlib,zipfile,sys
def extract(zpath):
    with zipfile.ZipFile(zpath) as z:
        if z.comment:
            assert z.comment==b"6d4f1276180dade29e1400faa365efd4396863ea"
        out={}
        questions={}
        for path in sorted(z.namelist()):
            if '/train_COT_OrderPerturb/experiment/' not in path or not path.endswith('.jsonl'):continue
            data=z.read(path)
            name=Path(path).name
            rows=[]
            for line in data.splitlines():
                item=json.loads(line)
                q=item['Q'].strip()
                x,y=map(int,re.findall(r'value:\s*(\d+)',q))
                assert questions.setdefault((x,y),q)==q
                rows.append([x,y,int(item['answer'])])
            out[name]=dict(sha256=hashlib.sha256(data).hexdigest(),rows=rows)
        return out
def overlap(data):
    keys=sorted(data)
    test='cot_dataset_test.jsonl'
    keys.remove(test)
    assert len(keys)==10
    def mapping(name,n):
        rows=data[name]['rows']
        vals={(x,y):a for x,y,a in rows}
        assert len(rows)==len(vals)==n
        return vals
    T=mapping(test,500)
    orig=mapping('cot_dataset_train_normal.jsonl',2000)
    for name in keys:
        tr=mapping(name,2000)
        common=set(T)&set(tr)
        print(name,len(common),len(common)/len(T))
        assert tr==orig and len(common)==124 and all(tr[k]==T[k] for k in common)
    assert data[test]['rows'][2]==data['cot_dataset_train_normal.jsonl']['rows'][1752]==[24,41,33]
    print("difference equivalent to",round(500*(.506-.386)),"items")
data=json.loads(Path(__file__).with_name('cot.json').read_text('utf8'))
if len(sys.argv)>1:
    assert extract(sys.argv[1])==data
overlap(data)
