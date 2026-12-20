from ctr_system.agents.state import Route, should_retry


def test_routes_are_fixed_enum():
    assert {r.value for r in Route} == {"eda", "train", "evaluate", "recommend", "rag"}


def test_retry_is_bounded():
    assert should_retry({"attempt": 0}, roc_auc=0.60, threshold=0.70)
    assert not should_retry({"attempt": 1}, roc_auc=0.60, threshold=0.70)
    assert not should_retry({"attempt": 0}, roc_auc=0.80, threshold=0.70)
