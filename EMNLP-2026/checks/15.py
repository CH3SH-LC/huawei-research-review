# 2026.findings-emnlp.1627 | PDF pp. 13
# https://aclanthology.org/2026.findings-emnlp.1627.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a=mean([.8608,.8868,.6957,.7867,.8784,.7810,.7982,.7660,.7895])
b=mean([.8692,.8970,1,.7851,.8853,.7866,.8083,.7701,.7890])
print(a,b,2*.6*.75/(.6+.75))
assert b>a>.7967>.7929
