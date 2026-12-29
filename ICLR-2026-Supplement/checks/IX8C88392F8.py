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
    require(1,'Yang Lin7','7Huawei Technologies Co., Ltd')
    require(28,'K-12 enrollment and 15-17 enrollment','[#Gold SQL]','Enrollment ( Ages 5 −17)')
    require(29,'following correct subtask and sub-SQL (denoted Response #1)','K–12 enrollment and 15–17 enrollment')
    assert page(29).split('We also collected')[0].count('Enrollment ( Ages 5 −17)')==2
    def above(ages):
        differences=[100-v for v in ages]
        avg=D(sum(differences))/len(differences)
        return differences,avg,[i+1 for i,v in enumerate(differences) if v>avg]
    assert above([15,30])==([85,70],D('77.5'),[1])
    assert above([95,90])==([5,10],D('7.5'),[2])
    print('Hypothetical ages 15-17 and ages 5-17',above([15,30]),above([95,90]))
    require(10,'CHASE-SQL (Pourreza et al., 2024), which leverages Gemini (But- terly, 2017)')
    require(12,'Adam Butterly. Gemini: Technical Report. PhD thesis, Dublin, National College of Ireland, 2017.')
    require(14,'CHASE-SQL: multi-path reasoning and preference optimized candidate selection in text-to-sql. CoRR, abs/2410.01943')
    from hashlib import sha256
    other=pdf.resolve().parents[1]/'related'/'CHASE-SQL-2410.01943v1.pdf'
    assert sha256(other.read_bytes()).hexdigest()=='61d1e379e733c38ed68a5a59cf3c96ac13941757957420ebc646883a03357fea'
    with fitz.open(other) as f:
        assert len(f)==30 and 'Gemini 1.5 pro on the BIRD development set' in ' '.join(f[6].get_text().split())
    print('CHASE-SQL v1 p. 7: Gemini 1.5 pro')
    print('Check the 2017 undergraduate project at https://norma.ncirl.ie/2639/ and pp. 1, 5 of the linked thesis')
    require(6,'α · simnode','(1 −α) · simstruct')
    require(31,'we vary α between 0, 0.25, 0.5, 0.75.','only node similarity or only structural similarity','Figure 9: Execution accuracy')
    print('Compare the four listed alpha values with the five ticks and data points in Figure 9 including 1.0')
    require(8,'CodeS-15B 65.8 48.8 42.4 58.5','Qwen2.5-Coder-7B 65.4 48.4 42.4 58.1')
    require(9,'it not only outperforms all other model-level baselines','LearNAT (7B) achieves a 1.0%↑on Spider-dev and a 1.1%↑on BIRD-dev over CodeS (7B)')
    require(28,'CodeS-15B 58.5 84.9 69.1','Qwen2.5-Coder-7B 58.1 86.4 69.5')
    print('BIRD and combined scores in Table 11',D('58.1')-D('58.5'), D('69.5')-D('69.1'))

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'IX8C88392F8.pdf')
