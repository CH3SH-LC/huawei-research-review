# 2026.emnlp-main.2160 | PDF pp. 6
# https://aclanthology.org/2026.emnlp-main.2160.pdf
if not __debug__: raise RuntimeError("Run without -O")
for row,total in [([24.63,51.93,70.46,56.59,16.37,35.22,23.71,1.90,1.80],31.3),([24.27,58.23,73.72,59.75,26.13,33.88,9.45,2.43,.42],32.12)]:
    print(sum(row)/9,total)
    assert abs(sum(row)/9-total)>.01
