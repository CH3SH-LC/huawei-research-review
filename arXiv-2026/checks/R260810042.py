# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260810042.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'cfa836f3ed302184c47f3b533a7a77e921a18cdded9e0076da27bc50b39af727', 'PDF version mismatch'
print('R260810042', 'PDF SHA-256 OK')
# Table 12, p. 19, in tenths of a percentage point.
# Wrong Tool, Missing Tool, User Constraint, Implicit Pref., Seq./Dep.
rows = {
    "Gemini 3.5 Flash": (795,165,417,110,843),
    "GLM-5": (698,271,431,78,915),
    "GPT-5.4": (482,456,535,61,965),
    "Hammer2.1-7B": (693,302,420,55,905),
    "Qwen 3.6 Plus": (733,217,450,50,917),
    "ToolACE-2.5-8B": (869,110,415,146,829),
    "Watt-Tool-8B": (903,82,409,166,821),
}
leaders = []
for name, row in rows.items():
    i = row.index(max(row))
    assert max(row)-sorted(row)[-2] > 1
    leaders.append(i)
    print(name, 'winner column', i+1, 'Wrong minus Seq./Dep. (pp)', (row[0]-row[-1])/10)
assert leaders == [4]*5+[0,0]
assert [r[0]-r[-1] for r in list(rows.values())[-2:]] == [40,82]
seq = [r[-1] for r in rows.values()]
assert (min(seq), max(seq)) == (821,965)
