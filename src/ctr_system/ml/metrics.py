"""Evaluation metrics for CTR prediction.

Primary: log-loss and ROC-AUC. Accuracy is never used to pick a winner —
clicks are the minority class, so accuracy rewards predicting "no click".
"""
import numpy as np
from sklearn.metrics import log_loss, roc_auc_score, average_precision_score


def evaluate(y_true, y_prob) -> dict:
    y_true = np.asarray(y_true)
    y_prob = np.clip(np.asarray(y_prob, dtype=float), 1e-15, 1 - 1e-15)
    return {
        "log_loss": float(log_loss(y_true, y_prob)),
        "roc_auc": float(roc_auc_score(y_true, y_prob)),
        "pr_auc": float(average_precision_score(y_true, y_prob)),
        "base_rate": float(y_true.mean()),
        "n": int(len(y_true)),
    }
