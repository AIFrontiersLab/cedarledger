"""Static configuration for the Frozen Base Model component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FrozenBaseModelConfig:
    name: str = "frozen_base_model"
    display_name: str = 'Frozen Base Model'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'The original pre-trained LLM weights are loaded in inference mode (no gradients computed).'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = FrozenBaseModelConfig()
