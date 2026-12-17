"""LoRA Modules.

Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation.
"""

from full_tuning_vs_adapters.components.lora_modules.adapter import ROLE, build
from full_tuning_vs_adapters.components.lora_modules.config import CONFIG, LoraModulesConfig
from full_tuning_vs_adapters.components.lora_modules.errors import LoraModulesError
from full_tuning_vs_adapters.components.lora_modules.service import LoraModulesService

__all__ = ["CONFIG", "ROLE", "build", "LoraModulesConfig", "LoraModulesError", "LoraModulesService"]
