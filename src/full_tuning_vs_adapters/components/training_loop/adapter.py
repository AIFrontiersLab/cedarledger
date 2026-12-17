"""Port and registry adapter for Training Loop.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.training_loop.config import CONFIG
from full_tuning_vs_adapters.components.training_loop.service import TrainingLoopService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class TrainingLoopPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> TrainingLoopService:
    return TrainingLoopService(services)
