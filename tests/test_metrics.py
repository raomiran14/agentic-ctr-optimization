from ctr_system.ml.metrics import evaluate


def test_evaluate_perfect_predictions():
    result = evaluate([0, 0, 1, 1], [0.01, 0.02, 0.98, 0.99])
    assert result["roc_auc"] == 1.0
    assert result["log_loss"] < 0.05
    assert result["base_rate"] == 0.5
