"""Static configuration for the Training Loop component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TrainingLoopConfig:
    name: str = "training_loop"
    display_name: str = 'Training Loop'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Standard fine-tuning loop where gradients are computed only for LoRA parameters. The base model remains static.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = TrainingLoopConfig()
