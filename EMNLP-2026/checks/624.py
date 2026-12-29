# 2026.findings-emnlp.1945 | PDF pp. 1/3/20
# https://aclanthology.org/2026.findings-emnlp.1945.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Optional local source check: pass README.md and train.py from the linked revision.
import sys
from pathlib import Path
if len(sys.argv)>1:
    readme,train=[Path(f).read_text("utf8") for f in sys.argv[1:]]
    assert "--select_best_by test_f1" in readme and "--epochs 30" in readme
    assert 'selection_metric == "test_f1"' in train and 'best_model.pt' in train
# Illustrative scores only, to distinguish the two selection criteria.
dev,test=[.85,.81],[.79,.83]
print(dev.index(max(dev)),test.index(max(test)))
assert dev.index(max(dev))!=test.index(max(test))
