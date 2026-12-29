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
    require(1,'Qianru Meng3,4','4Huawei','2612.28679v1')
    require(5,'20,655 dialogue cases')
    require(18,'World situatedness (state-following)','Epistemic governance (state-following)','Social-relational pragmatics (state-following)','Dialogue management (state-following)','Narrative-task agency (state-following)')
    require(50,'14 unconstrained systems','matched rows reweight state-following')
    def counts(text):
        return [int(n.replace(',','')) for n in re.findall(r'(?<![\d,])(?:1,\d{3}|[89]\d\d)\b',text)]
    def audit(fig,tab):
        games_text=fig.split('Cases per game')[1].split('0 2,000')[0]
        games=[int(n.replace(',','')) for n in re.findall(r'\b\d,\d{3}\b',games_text)]
        vals=counts(fig.split('Cases per capability')[1].split('0 500 1,000 cases')[0])
        assert len(games)==7 and len(vals)==21
        totals=[sum(vals[i:i+3]) for i in range(0,21,3)]
        assert totals==[2849,2687,2808,2964,3415,2836,3096]
        derived=[totals[0],sum(totals[1:6]),totals[-1]]
        reported=[int(v.replace(',',''))for v in re.findall(r'(?:Stable|State-following|Robustness) ([\d,]+) ',tab)]
        assert reported==[2849,14676,3096]
        assert sum(games)==sum(derived)==20655 and sum(reported)==20621
        assert [a-b for a,b in zip(derived,reported)]==[0,34,0]
        print('各领域 / domains',totals,'图 / figure',derived,'表 / table',reported)
    audit(page(6),page(50))
    common=page(48).split('NPC–cap 1 ')[-1].split('2 LFM2.5-350M')[0]
    m=[int(v.replace(',',''))for v in re.findall(r'\b20,\d{3}\b',common)]
    assert len(m)==14 and (min(m),max(m))==(20575,20620)
    print('14 个系统的可评分数范围 / scorable range for 14 systems',min(m),max(m))
    from hashlib import sha256
    p=Path(__file__).resolve().parents[1]/'sources'/'R261228679'/'project.pdf'
    assert sha256(p.read_bytes()).hexdigest()=='9ed5f1cdcad2ec92e04f56bb3e51dde1f0c54c6ff0590201ac4eca709f6532ea'
    with fitz.open(p) as other:
        assert len(other)==62
        audit(*[' '.join(other[i].get_text().split()) for i in [5,49]])

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261228679.pdf')
