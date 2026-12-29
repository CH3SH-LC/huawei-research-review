# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260922106.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'ac50fb8745d8c7521dcdaa1df9a21db393549eec4ff579a3ed14064bbc8c2c49', 'PDF version mismatch'
print('R260922106', 'PDF SHA-256 OK')
# Eq. (1) and text following Eq. (3), p. 4. Shape checks only.
def product(left, right):
    return (left[0], right[1]) if left[1] == right[0] else None

d, C = 2, 3
up_T = gate_T = (d, C)
down_T = (C, d)
literal_X = (1, C)
assert product(literal_X, up_T) is None
assert product(literal_X, gate_T) is None
ffn_X = (1, d)
a, b = product(ffn_X, up_T), product(ffn_X, gate_T)
assert a == b == (1, C)
Z = a  # elementwise product preserves shape
assert product(Z, down_T) == (1, d)
print("Literal input incompatible:", literal_X, up_T)
print("FFN input, gated activation, output:", ffn_X, Z, product(Z, down_T))
