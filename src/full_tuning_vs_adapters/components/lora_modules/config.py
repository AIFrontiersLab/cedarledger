"""Static configuration for the LoRA Modules component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LoraModulesConfig:
    name: str = "lora_modules"
    display_name: str = 'LoRA Modules'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = LoraModulesConfig()
