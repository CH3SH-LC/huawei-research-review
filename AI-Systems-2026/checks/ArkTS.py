# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'ArkTS.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='929a204a961cda7cc9d66fbfc6e2382d3a9aa6d2884f29109a9006ded9f5509e'
print('ArkTS PDF verified')
import json,csv,io
record=json.loads((Path(__file__).resolve().parents[1]/'sources'/'ArkTS.json').read_text('utf8'))
assert record['header']==['instruction'] and record['widths']==[1]*100
print(record['header'],len(record['widths']),set(record['widths']))
if len(sys.argv)>2:
 raw=Path(sys.argv[2]).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==record['sha256']
 rows=list(csv.reader(io.StringIO(raw.decode('utf8'))))
 assert rows[0]==record['header'] and [len(row) for row in rows[1:]]==record['widths']
 print('CSV verified')
