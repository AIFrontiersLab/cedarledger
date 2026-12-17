"""Ports: the interfaces the application core requires from the outside world.

Adapters under ``full_tuning_vs_adapters.adapters`` implement these protocols. The core never
imports an adapter directly; the composition root (``container.py``) wires them.
"""

from full_tuning_vs_adapters.ports.audit import AuditSink
from full_tuning_vs_adapters.ports.cache import RankingCache
from full_tuning_vs_adapters.ports.corpus import CorpusRepository
from full_tuning_vs_adapters.ports.event_bus import EventBus
from full_tuning_vs_adapters.ports.repository import RunRepository
from full_tuning_vs_adapters.ports.scorer import RelevanceScorer

__all__ = ["AuditSink", "CorpusRepository", "EventBus", "RankingCache", "RelevanceScorer", "RunRepository"]
