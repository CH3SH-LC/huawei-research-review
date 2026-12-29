from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A070.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b983629c131bc2b5d67761a61073a5bf8043854693e2a38d6381bf4677ce7511'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'highest scores on all datasets' in p(6) and 'superior performance across all metrics' in p(6)
t=p(6).split('RoBERTa SST2')[1].split('Table 2:')[0]
t=re.sub('±[0-9.]+','',t)
rows=[]
for key in ['FT†','Adapter†','LoRA∗','LoRA-oBAR∗','LoRA-nBAR∗','EFMLoRA']:
 rows.append([float(x) if x!='-' else -1 for x in t.split(key+' ')[1].split()[:8]])
ranks=[(v>max(row[j] for row in rows[:-1]))-(v<max(row[j] for row in rows[:-1])) for j,v in enumerate(rows[-1])]
assert [ranks.count(x) for x in [1,0,-1]]==[3,2,3]
assert 'GPT-2 L (LoRA) 0.77M 69.9 8.82 46.8 71.8 2.53' in p(7) and 'GPT-2 L (EFMLoRA) 0.77M 70.2 8.84 46.8 71.8 2.52' in p(7)
v=list(map(float,re.findall(r'(\d+\.\d)±',p(6).split('FMLoRA ')[1])[:6]))
assert round(sum(v),1)==498.0
print(ranks,sum(v)/6)
