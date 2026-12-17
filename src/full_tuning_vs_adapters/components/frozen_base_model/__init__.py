"""Frozen Base Model.

The original pre-trained LLM weights are loaded in inference mode (no gradients computed).
"""

from full_tuning_vs_adapters.components.frozen_base_model.adapter import ROLE, build
from full_tuning_vs_adapters.components.frozen_base_model.config import CONFIG, FrozenBaseModelConfig
from full_tuning_vs_adapters.components.frozen_base_model.errors import FrozenBaseModelError
from full_tuning_vs_adapters.components.frozen_base_model.service import FrozenBaseModelService

__all__ = ["CONFIG", "ROLE", "build", "FrozenBaseModelConfig", "FrozenBaseModelError", "FrozenBaseModelService"]
