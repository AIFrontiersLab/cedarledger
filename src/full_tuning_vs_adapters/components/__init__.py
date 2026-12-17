"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from full_tuning_vs_adapters.components.frozen_base_model import adapter as _frozen_base_model
from full_tuning_vs_adapters.components.lora_modules import adapter as _lora_modules
from full_tuning_vs_adapters.components.ranking_cache import adapter as _ranking_cache
from full_tuning_vs_adapters.components.signal_enricher import adapter as _signal_enricher
from full_tuning_vs_adapters.components.token_budget_governor import adapter as _token_budget_governor
from full_tuning_vs_adapters.components.training_loop import adapter as _training_loop

COMPONENT_FACTORIES = {
    "frozen_base_model": (_frozen_base_model.ROLE, _frozen_base_model.build),
    "lora_modules": (_lora_modules.ROLE, _lora_modules.build),
    "training_loop": (_training_loop.ROLE, _training_loop.build),
    "signal_enricher": (_signal_enricher.ROLE, _signal_enricher.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
    "token_budget_governor": (_token_budget_governor.ROLE, _token_budget_governor.build),
}
