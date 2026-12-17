"""Pre- and post-conditions for Training Loop.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.training_loop.config import TrainingLoopConfig
from full_tuning_vs_adapters.components.training_loop.errors import TrainingLoopContractViolation
from full_tuning_vs_adapters.components.training_loop.models import TrainingLoopInput


def validate_input(ctx, config: TrainingLoopConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise TrainingLoopContractViolation(
            "too many candidates for training_loop",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: TrainingLoopInput, config: TrainingLoopConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise TrainingLoopContractViolation("duplicate candidate ids after training_loop")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise TrainingLoopContractViolation(
                "training_loop introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise TrainingLoopContractViolation("training_loop produced an unsorted ranking")
