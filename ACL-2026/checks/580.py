# 2026.findings-acl.1619 | PDF pp. 6/7/16/18
# https://aclanthology.org/2026.findings-acl.1619.pdf
if not __debug__: raise RuntimeError("Run without -O")
from itertools import product
rows=[[69.86,54.61,58.87,52.84,52.13,72.70,82.62,58.87,66.31,58.16,59.93,78.37],
[52.96,24.30,44.24,52.02,61.99,57.32,79.13,33.96,47.66,63.86,72.90,75.39],
[55.21,51.04,46.88,37.50,30.21,58.33,57.29,50,55.21,44.79,42.71,57.29],
[90.01,57.55,74.55,65.52,66.83,79.79,90.84,61.24,77.05,66.23,73.25,86.92]]
opts=[[n for n in range(1,1541) if all(abs(round(3*n*q/100)*100/(3*n)-q)<=.00500001 for q in row)] for row in rows]
sol=[ns for ns in product(*opts) if sum(ns)==1540]
print(sol)
assert sol==[(282,321,96,841)]
vals=[round(sum(round(row[j]*3*n/100) for n,row in zip(sol[0],rows))*100/4620,4) for j in [6,10]]
print(vals)
assert vals==[84.8052,68.8312]
