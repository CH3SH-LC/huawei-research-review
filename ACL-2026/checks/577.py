# 2026.findings-acl.1409 | PDF pp. 5/6/13/18
# https://aclanthology.org/2026.findings-acl.1409.pdf
if not __debug__: raise RuntimeError("Run without -O")
task=[1919,1329,3591,1583]
w=[1306,533,521,1798,1494,1395,1375]
def avg(row,weights): return sum(a*b for a,b in zip(row,weights))/sum(weights)
assert sum(task)==sum(w)==8422
assert round(avg([26.32,49.81,70.59,35.44],task),2)==50.62
reported=[[50.62,16.96],[71.10,28.21],[73.51,47.40],[79.48,51.97]]
disc=[[62.78, 20.59, 62.28, 16.51, 64.68, 20.53, 61.56, 17.74, 68.13, 21.75, 55.48, 20.93, 61.89, 22.54], [70.9, 36.21, 71.48, 37.71, 75.04, 39.53, 76.14, 37.48, 77.24, 41.23, 73.26, 36.7, 73.23, 38.61], [79.17, 49.54, 79.54, 44.65, 80.23, 47.21, 81.59, 49.77, 81.72, 52.27, 78.63, 50.82, 78.25, 50.69], [77.33, 49.08, 77.86, 50.84, 79.07, 53.55, 80.58, 51.5, 82.93, 55.89, 78.42, 51.32, 78.18, 51.56]]
v=[[avg(r[k::2],w) for k in range(2)] for r in disc]
print(v)
assert min(disc[0][::2])>50.62
assert all(abs(v[j][k]-reported[j][k])>2.6 for j in range(3) for k in range(2))
assert v[2][0]>v[3][0] and reported[2][0]<reported[3][0]
