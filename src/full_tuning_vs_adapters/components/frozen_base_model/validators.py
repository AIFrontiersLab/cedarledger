"""Pre- and post-conditions for Frozen Base Model.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.frozen_base_model.config import FrozenBaseModelConfig
from full_tuning_vs_adapters.components.frozen_base_model.errors import FrozenBaseModelContractViolation
from full_tuning_vs_adapters.components.frozen_base_model.models import FrozenBaseModelInput


def validate_input(ctx, config: FrozenBaseModelConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise FrozenBaseModelContractViolation(
            "too many candidates for frozen_base_model",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: FrozenBaseModelInput, config: FrozenBaseModelConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise FrozenBaseModelContractViolation("duplicate candidate ids after frozen_base_model")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise FrozenBaseModelContractViolation(
                "frozen_base_model introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise FrozenBaseModelContractViolation("frozen_base_model produced an unsorted ranking")
