# 2026.emnlp-main.2424 | PDF pp. 7
# https://aclanthology.org/2026.emnlp-main.2424.pdf
if not __debug__: raise RuntimeError("Run without -O")
for x,off,on,y in [(2.017,1.9114,1.9795,1.89),(2.0089,1.9161,1.9749,1.72)]:
    print(100*(x/off-1),100*(x/on-1))
    assert round(100*(x/on-1),2)==y and 100*(x/off-1)>y
