"""Errors raised by Frozen Base Model. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class FrozenBaseModelError(StageError):
    code = "frozen_base_model_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("frozen_base_model", message, retryable=retryable, details=details)


class FrozenBaseModelContractViolation(FrozenBaseModelError):
    code = "frozen_base_model_contract_violation"
