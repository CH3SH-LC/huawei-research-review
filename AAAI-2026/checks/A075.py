from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A075.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0785b1d16cf42c1cd0401583e42c0f40c709bb154ac96e640381b13e545194cc'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'DICEPTION 0.075 0.945 0.072 0.939 Ours 0.048 0.981' in p(6)
assert '+4.8% over DICEPTION on KITTI' in p(6) and 'OneDiffusion 0.101 0.908' in p(6)
assert all(len(re.findall(key+r' 0\.',p(6)))==2 for key in ['GeoWizard','DepthFM'])
assert 'Vision Bridge' in p(2) and 'Visual Bridge' in p(3)
assert 100*(.9815/.9445-1)<4.75
print(100*(.981/.945-1),100*(.981/.908-1),100*(.9815/.9445-1))
