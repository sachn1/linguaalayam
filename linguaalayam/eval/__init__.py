"""Evaluation package — dataset loading, retrieval metrics, and eval runner."""

from .dataset import BLOCKED_INTENTS, EvalQuery, load_dataset
from .metrics import (
    bootstrap_ci,
    hit_rate,
    hit_rate_at_1,
    intent_breakdown,
    metric_intervals,
    mrr,
    tool_breakdown,
)
from .runner import QueryResult, run_eval

__all__ = [
    "EvalQuery",
    "BLOCKED_INTENTS",
    "load_dataset",
    "QueryResult",
    "run_eval",
    "hit_rate",
    "hit_rate_at_1",
    "mrr",
    "bootstrap_ci",
    "metric_intervals",
    "tool_breakdown",
    "intent_breakdown",
]
