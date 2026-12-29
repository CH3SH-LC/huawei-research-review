# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AllianceCoder.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='200fb68b41e918b3b16d82b84950a3442c1f1a2c3e214d39764be99450f762fe'
print('AllianceCoder PDF verified')
table2=[3775,4451,4704,3652,4130,4147]
table4=[3775,4451,4704,3652,4130,4147]
table8=[3775,4451,4704,3652,4130,4174]
assert table2==table4 and table2[:5]==table8[:5]
assert table8[5]-table2[5]==27 and table2[5]>4130
print('Table 2 vs 8, percentage points:',(table8[5]-table2[5])/100)
print('Visually compare section 5.1 with Tables 2 and 7 in the attached excerpts.')
