"""Download/sample the Avazu CTR dataset.

The dataset is never committed to git. Get it from Kaggle:
  https://www.kaggle.com/c/avazu-ctr-prediction
Competition rules restrict use; academic use with citation
(Steve Wang and Will Cukierski, 2014) — supervisor confirmation pending.
Place train.gz under data/ locally, then run scripts/run_eda.py.
"""
import os
import sys

path = os.path.join("data", "train.gz")
if not os.path.exists(path):
    print("Avazu train.gz not found at data/train.gz")
    print("Download it from Kaggle (link in this file's docstring), place it in data/, re-run.")
    sys.exit(1)
print("Found", path, "- ready for scripts/run_eda.py")
