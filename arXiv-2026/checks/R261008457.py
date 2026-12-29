# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261008457.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '03a6cefd12ae0b5f08b5cb888e223b93d796814037efb404469a606a99f9b5cb', 'PDF version mismatch'
print('R261008457', 'PDF SHA-256 OK')
from statistics import median, median_low, median_high
baseline = list(range(1,179))
changed = [10000] + baseline[1:]
assert len(baseline) == len(changed) == 178
assert sum(x != y for x,y in zip(baseline, changed)) == 1
assert sorted(changed)[88:90] == [90,91]
assert median(baseline) == 89.5 and median(changed) == 90.5
for measure in (median, median_low, median_high):
    print(measure.__name__, measure(baseline), measure(changed))
    assert measure(changed) - measure(baseline) == 1
    assert measure([10**9] + baseline[1:]) == measure(changed)
