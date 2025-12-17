from dataclasses import dataclass
from typing import List, Optional

from knowledge_management.http.services.qa_service import QAService


@dataclass
class QASource:
    id: str
    title: str
    distance: Optional[float]


@dataclass
class QAResult:
    success: bool
    answer: Optional[str] = None
    sources: Optional[List[QASource]] = None
    context_count: int = 0
    error: Optional[str] = None


class KnowledgeQAUseCase:
    def __init__(self, qa_service: QAService = None):
        self.qa_service = qa_service or QAService()

    def execute(self, question: str, top_k: int = 10) -> QAResult:
        raw = self.qa_service.generate_answer(question, top_k=top_k)
        if not raw.get("success"):
            return QAResult(success=False, error=raw.get("error"))

        sources_raw = raw.get("sources", []) or []
        sources = [
            QASource(
                id=str(s.get("id")),
                title=s.get("title") or "",
                distance=s.get("distance"),
            )
            for s in sources_raw
        ]
        return QAResult(
            success=True,
            answer=raw.get("answer"),
            sources=sources,
            context_count=int(raw.get("context_count", 0)),
        )
