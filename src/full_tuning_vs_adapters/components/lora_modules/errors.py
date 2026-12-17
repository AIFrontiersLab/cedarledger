"""Errors raised by LoRA Modules. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class LoraModulesError(StageError):
    code = "lora_modules_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("lora_modules", message, retryable=retryable, details=details)


class LoraModulesContractViolation(LoraModulesError):
    code = "lora_modules_contract_violation"
