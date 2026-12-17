"""Errors raised by Training Loop. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class TrainingLoopError(StageError):
    code = "training_loop_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("training_loop", message, retryable=retryable, details=details)


class TrainingLoopContractViolation(TrainingLoopError):
    code = "training_loop_contract_violation"
