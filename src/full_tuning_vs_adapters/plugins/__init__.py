"""Extension points: stage factories and lifecycle hooks."""

from full_tuning_vs_adapters.plugins.hooks import HookManager
from full_tuning_vs_adapters.plugins.registry import StageRegistry

__all__ = ["HookManager", "StageRegistry"]
