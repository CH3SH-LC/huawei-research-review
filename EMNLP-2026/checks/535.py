# 2026.emnlp-main.512 | PDF pp. 5/11/12
# https://aclanthology.org/2026.emnlp-main.512.pdf
if not __debug__: raise RuntimeError("Run without -O")
model="Qwen3-8B"
print("Methods: 4B. Checkpoint:", model)
assert model.split("-")[-1]!="4B"
