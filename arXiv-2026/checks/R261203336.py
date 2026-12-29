# Public author manuscript https://arxiv.org/pdf/2612.03336v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261203336.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='110cc7c183f0fcfa369091fde039eecc74a6b4ae28ea6b2c8a7d17cdc2234dc1'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Conghao Xiong1,2' in p(1) and 'Chaofan Tao2' in p(1) and '2Huawei Technologies Ltd.' in p(1)
assert 'Badertdinov et al., 2026' in p(3) and 'Yang et al., 2026b' in p(9)
# Manually checked NeurIPS BibTeX fields. URLs and DOI records are in the report.
refs=[['SWE-rebench', 'SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents', '10.52202/085713-0788', 2025, '22db698ca3f7b1f4e6e4b2720144824d21606494e75388cad0b3be6f8fd5ba64'], ['SWE-smith', 'SWE-smith: Scaling Data for Software Engineering Agents', '10.52202/085713-3239', 2025, '28f981d24260f46edb0ffee99bb3e9b978b33959ee3af85ba073c374a3f62a5a']]
for (name,title,doi,year,sha),pg,author,suffix in zip(refs,(13,16),('Ibragim Badertdinov','John Yang, Kilian Lieret'),('','b')):
 text=p(pg)
 assert title.lower() in text.lower() and author in text
 tail=text.lower().split(title.lower(),1)[1]
 m=re.match(r'[.] advances in neural information processing systems, 38, (\d{4})([a-z]?)[.]',tail)
 assert int(m[1])==2026 and m[2]==suffix and int(m[1])!=year
 print(name,m[1]+m[2],doi,year)
 if True:
  bib=Path(sys.argv[2] if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources'/'R261203336',name+'.bib').read_text('utf8')
  assert hashlib.sha256(bib.encode()).hexdigest()==sha
  assert title in bib and doi in bib and 'year = {2025}' in bib and 'volume = {38,' in bib
