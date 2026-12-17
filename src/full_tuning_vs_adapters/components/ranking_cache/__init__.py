"""Ranking Cache.

Short-circuits repeated identical requests with a TTL-bounded ranking cache keyed by principal.
"""

from full_tuning_vs_adapters.components.ranking_cache.adapter import ROLE, build
from full_tuning_vs_adapters.components.ranking_cache.config import CONFIG, RankingCacheConfig
from full_tuning_vs_adapters.components.ranking_cache.errors import RankingCacheError
from full_tuning_vs_adapters.components.ranking_cache.service import RankingCacheService

__all__ = ["CONFIG", "ROLE", "build", "RankingCacheConfig", "RankingCacheError", "RankingCacheService"]
