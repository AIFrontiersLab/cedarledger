"""Pre- and post-conditions for LoRA Modules.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.lora_modules.config import LoraModulesConfig
from full_tuning_vs_adapters.components.lora_modules.errors import LoraModulesContractViolation
from full_tuning_vs_adapters.components.lora_modules.models import LoraModulesInput


def validate_input(ctx, config: LoraModulesConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise LoraModulesContractViolation(
            "too many candidates for lora_modules",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: LoraModulesInput, config: LoraModulesConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise LoraModulesContractViolation("duplicate candidate ids after lora_modules")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise LoraModulesContractViolation(
                "lora_modules introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise LoraModulesContractViolation("lora_modules produced an unsorted ranking")
