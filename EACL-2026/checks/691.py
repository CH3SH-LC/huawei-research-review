# 2026.eacl-long.149 | PDF pp. 5/25/26/27
# https://aclanthology.org/2026.eacl-long.149.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Dataset order: Musan, FSD50K, WHAM
assert 12>6
by_source=[[.20,.12,.26],[.16,.09,.20],[.32,.13,.29]]
by_test=[[.20,.12,.26],[.16,.09,.20],[.32,.13,.29]]
assert by_source==by_test
diff=[(i,j,by_source[j][i],by_test[i][j]) for i in range(3) for j in range(3) if by_source[j][i]!=by_test[i][j]]
print(diff)
assert len(diff)==6
