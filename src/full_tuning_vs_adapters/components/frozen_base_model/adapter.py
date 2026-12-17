"""Port and registry adapter for Frozen Base Model.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.frozen_base_model.config import CONFIG
from full_tuning_vs_adapters.components.frozen_base_model.service import FrozenBaseModelService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class FrozenBaseModelPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> FrozenBaseModelService:
    return FrozenBaseModelService(services)
