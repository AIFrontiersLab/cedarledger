"""Stage catalog for Full Tuning vs. Adapters.

Declares the default stage order and registers every built-in and component stage
with the plugin registry. Imports of stage classes are deferred so configuration
modules can read ``DEFAULT_STAGE_ORDER`` without import cycles.
"""

from __future__ import annotations

DEFAULT_STAGE_ORDER = [
    "intake",
    "corpus_retrieval",
    "signal_enricher",
    "ranking_cache",
    "frozen_base_model",
    "lora_modules",
    "training_loop",
    "graceful_fallback",
    "access_policy",
    "token_budget_governor",
    "answer_assembly",
]

BUILTINS = {
    "intake": "ingest",
    "corpus_retrieval": "retrieve",
    "relevance_scoring": "score",
    "access_policy": "policy",
    "graceful_fallback": "fallback",
    "answer_assembly": "answer",
}

COMPONENTS = [
    {"name": 'Frozen Base Model', "slug": "frozen_base_model", "role": "score", "origin": "spec"},
    {"name": 'LoRA Modules', "slug": "lora_modules", "role": "score", "origin": "spec"},
    {"name": 'Training Loop', "slug": "training_loop", "role": "score", "origin": "spec"},
    {"name": 'Signal Enricher', "slug": "signal_enricher", "role": "enrich", "origin": "padded"},
    {"name": 'Ranking Cache', "slug": "ranking_cache", "role": "cache", "origin": "padded"},
    {"name": 'Token Budget Governor', "slug": "token_budget_governor", "role": "budget", "origin": "padded"},
]


def register_all(registry) -> None:
    from full_tuning_vs_adapters.components import COMPONENT_FACTORIES
    from full_tuning_vs_adapters.stages import ROLE_CLASSES

    for name, role in BUILTINS.items():
        cls = ROLE_CLASSES[role]
        registry.register(name, role, lambda services, cls=cls, name=name: cls(name, services), source="builtin")
    for name, (role, factory) in COMPONENT_FACTORIES.items():
        registry.register(name, role, factory, source="component")
