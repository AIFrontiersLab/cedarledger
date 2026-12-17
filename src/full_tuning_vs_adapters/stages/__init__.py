"""Role implementations. Components specialise one of these strategies."""

from full_tuning_vs_adapters.stages.answer import AnswerStage
from full_tuning_vs_adapters.stages.approval import ApprovalStage
from full_tuning_vs_adapters.stages.audit import AuditStage
from full_tuning_vs_adapters.stages.base import Stage, StageServices
from full_tuning_vs_adapters.stages.budget import BudgetStage
from full_tuning_vs_adapters.stages.cache import CacheStage
from full_tuning_vs_adapters.stages.enrich import EnrichStage
from full_tuning_vs_adapters.stages.fallback import FallbackStage
from full_tuning_vs_adapters.stages.ingest import IngestStage
from full_tuning_vs_adapters.stages.policy import PolicyStage
from full_tuning_vs_adapters.stages.retrieve import RetrieveStage
from full_tuning_vs_adapters.stages.score import ScoreStage

ROLE_CLASSES: dict[str, type[Stage]] = {
    "ingest": IngestStage,
    "retrieve": RetrieveStage,
    "enrich": EnrichStage,
    "score": ScoreStage,
    "cache": CacheStage,
    "policy": PolicyStage,
    "budget": BudgetStage,
    "approval": ApprovalStage,
    "fallback": FallbackStage,
    "audit": AuditStage,
    "answer": AnswerStage,
}

__all__ = ["ROLE_CLASSES", "Stage", "StageServices", *[cls.__name__ for cls in ROLE_CLASSES.values()]]
