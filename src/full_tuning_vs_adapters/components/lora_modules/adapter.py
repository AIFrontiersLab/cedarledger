"""Port and registry adapter for LoRA Modules.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.lora_modules.config import CONFIG
from full_tuning_vs_adapters.components.lora_modules.service import LoraModulesService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class LoraModulesPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> LoraModulesService:
    return LoraModulesService(services)
