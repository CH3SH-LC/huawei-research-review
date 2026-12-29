# 2026.emnlp-main.1971 | PDF pp. 7
# https://aclanthology.org/2026.emnlp-main.1971.pdf
if not __debug__: raise RuntimeError("Run without -O")
rows=[[2.76,3.53,3.97,7.37,4.41],[2.78,5.06,1.97,2.24,3.01],[3.08,5.08,4.87,4.82,4.46],[2.39,2.68,1.55,1.47,2.00]]
coeff=[11,-73,51,195]
s=[sum(c*x for c,x in zip(coeff,col)) for col in zip(*rows)]
print(sum(rows[-1][:4])/4,s)
assert min(s[:4])-s[4]>.01*sum(map(abs,coeff))
