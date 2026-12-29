# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260531590.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '764286dc5133f5b19af7f0c8b5493cb8a6582ae7b8ff8257435ce15ea01ed4aa', 'PDF version mismatch'
print('R260531590', 'PDF SHA-256 OK')
# Manual transcription of caption, methods, and Appendix C.
caption, methods, appendix_results = 18, 18, 14
assert caption == methods != appendix_results
prompts = 3*6
assert 8*prompts == 144
print('participant statements:',caption,methods,appendix_results,'videos:',8*prompts)
table = {'EI':572,'TVA':1533}
text = {'EI':572,'TA':1533}
assert table['TVA'] == text['TA'] and table['EI'] == text['EI']
print('labels at 1.533:', 'TVA in Table 1b, TA in Section 5.2')
