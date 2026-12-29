from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A052.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9b4591d9873c6c1517aa1a6837679da773d39b3606994678d16864aac3afa06b'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert '910b chip delivers 256 TFLOPS (FP16), 32GB' in p(3)
assert 'Ascend 910b 40GB 376' in p(4) and 'All experiments use identical hyperparameters' in p(4)
for batch in (1,2): assert p(5).count('910b 40G 16 '+str(batch)+' ')==2
g=p(6).split('Graphcast Pytorch')[1].split('AI-GOMS')[0]
assert 'DCU' not in g and '1.035' in g and '1.169' in g
assert 'higher inference times on both the Ascend 910b and DCU' in p(5)
print(376-256,40-32,g)
