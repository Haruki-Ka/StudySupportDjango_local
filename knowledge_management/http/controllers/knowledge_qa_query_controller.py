import logging
from dataclasses import asdict
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from knowledge_management.http.usecases.knowledge_qa_usecase import KnowledgeQAUseCase

logger = logging.getLogger(__name__)


class KnowledgeQAQueryController(APIView):
    def post(self, request):
        if (
            "question" not in request.data
            or not isinstance(request.data.get("question"), str)
            or not request.data.get("question").strip()
        ):
            return Response(
                {"success": False, "error": "question is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        question = request.data.get("question").strip()
        try:
            top_k = int(request.data.get("top_k", 5))
        except Exception:
            top_k = 5

        usecase = KnowledgeQAUseCase()
        result = usecase.execute(question=question, top_k=top_k)

        if result.success:
            payload = {
                "answer": result.answer,
                "sources": [asdict(s) for s in (result.sources or [])],
                "context_count": result.context_count,
            }
            return Response(
                {"success": True, "result": payload}, status=status.HTTP_200_OK
            )

        else:
            logger.error("KnowledgeQA failed: %s", result.error)
            return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
