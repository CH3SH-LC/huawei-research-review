# 2026.findings-emnlp.1518 | PDF pp. 19
# https://aclanthology.org/2026.findings-emnlp.1518.pdf
if not __debug__: raise RuntimeError("Run without -O")
a=set("Comprehensiveness Diversity Empowerment Logical Readability".split())
b=set("Comprehensiveness Empowerment Relevance Consistency Clarity Logical".split())
print(sorted(a-b),sorted(b-a))
assert len(a&b)==3
