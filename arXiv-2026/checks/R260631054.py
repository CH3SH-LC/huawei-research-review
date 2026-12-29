# Public author manuscript https://arxiv.org/pdf/2606.31054v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260631054.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6515d5e555f9bdd652e801138c080e3ced078670c4e62892c96cb41b3c99e350'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert len(pages)==18 and 'References' in p(15) and '44. Zou' in p(18)
hits=[n for n,t in pages.items() for m in re.finditer('appendix',t,re.I)]
assert hits==[8,9,12,12,13]
assert '4.1 Cross-Attention-based' in p(6) and 'fusion weights' in p(8)
assert 'including strategies in Section 4.2' in p(7)
assert 'previously synthesized visual anchor' in p(9)
with fitz.open(pdf) as doc:
 assert not doc.embfile_names()
 assert any(link.get('page')==8 and 280<link['from'].y0<300 for link in doc[6].get_links())
print('Appendix mentions',hits,'last page',p(18)[-60:])

# v1。Jiajun Li、Yi Tu 对应 2。与 E013 不同原件。表 2b 的比值可兼容显示前舍入。表 1 与表 2b 的 CHAIRs 不同，未明示同一取样。摘要降幅概括涉及不同指标，暂不列。
assert 'Jiajun Li2, Yi Tu2' in p(1)
assert '10.75 3.96 48.8' in p(12) and '3.84 1.42 26.3' in p(12)
assert round(3.84/2.71,2)==1.42
assert round(10.75/2.714,2)==3.96 and round(2.714,2)==2.71
print('Compatible with rounding of base time')
