# 2026.findings-acl.1877 | PDF pp. 6/7
# https://aclanthology.org/2026.findings-acl.1877.pdf
if not __debug__: raise RuntimeError("Run without -O")
for a,b,c,d in [(.623,.544,.576,.541),(.582,.551,.578,.547)]:
    print(a-b,c-d)
    assert a>b and c>d
assert .623-.544>2*(.576-.541)
