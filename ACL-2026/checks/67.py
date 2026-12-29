# 2026.acl-long.314 | PDF pp. 2/5/13/15
# https://aclanthology.org/2026.acl-long.314.pdf
if not __debug__: raise RuntimeError("Run without -O")
from itertools import product
from collections import Counter
def verdict(bits,figure):
    same,correct=bits[:6],bits[6:]
    k=sum(a and c for a,c in zip(same,correct))
    if any(not a and c for a,c in zip(same,correct)): return "MULTI"
    if all(same): return "EASY"
    if not k: return "UNSOLV"
    challenging=10*k<54 if figure else 10*k>=54
    return "PASS" if challenging else "NO PASS"
for figure in (False,True):
    counts=Counter(verdict(bits,figure) for bits in product((0,1),repeat=12))
    print("Figure 2" if figure else "Algorithm 1",counts)
    assert sum(counts.values())==4096 and bool(counts["PASS"])==figure
# Optional: supply a local train.parquet from the pinned revision with pyarrow installed.
if __name__=="__main__" and len(__import__("sys").argv)>1:
    import hashlib,sys
    from pathlib import Path
    import pyarrow.parquet as pq
    f=Path(sys.argv[1])
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2cae9430bc7378586228efba77a70566976dc152ccfdc43a725b86ee23dca820"
    questions=pq.read_table(f,columns=["question"])["question"].to_pylist()
    assert len(questions)==len(set(questions))==3444
    print(len(questions))
