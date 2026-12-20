"""Typed workflow state and routing contract.

Deterministic control flow: code owns transitions; the LLM only outputs a
schema-validated route choice for ambiguous requests. State stores IDs and
summaries, never dataframes (checkpoints serialise state every step).
"""
from enum import Enum
from typing import TypedDict


class Route(str, Enum):
    EDA = "eda"
    TRAIN = "train"
    EVALUATE = "evaluate"
    RECOMMEND = "recommend"
    RAG = "rag"


class WorkflowState(TypedDict, total=False):
    request_id: str
    route: Route
    dataset_id: str
    model_run_id: str
    metrics: dict
    attempt: int            # bounded retry counter (max 1 retry)
    recommendation_ids: list
    approval: dict          # {decision, approver_id, edited_text}
    audit_events: list
    error: dict


MAX_RETRIES = 1


def should_retry(state: WorkflowState, roc_auc: float, threshold: float) -> bool:
    """Evaluation gate: one bounded improvement attempt, never an open loop."""
    return state.get("attempt", 0) < MAX_RETRIES and roc_auc < threshold
