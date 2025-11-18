from dataclasses import asdict
import logging

from ..requests.generate_answer_serializer import GenerateAnswerSerializer
from ..usecases.generate_answer_usecase import GenerateAnswerUseCase, AnswerResult

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


class GenerateAnswerController(APIView):
    def post(self, request):
        serializer = GenerateAnswerSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"success": False, "error": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        validated_data = serializer.validated_data
        query = validated_data["query"]

        usecase = GenerateAnswerUseCase()
        result: AnswerResult = usecase.execute(question=query)

        if result.success:
            return Response(
                {
                    "success": True,
                    "answer": result.answer,
                    "sources": result.sources or [],
                    "model": result.model,
                },
                status=status.HTTP_200_OK,
            )

        # エラーハンドリング（簡易マッピング）
        err_text = (result.error or "").lower()
        http_status = status.HTTP_500_INTERNAL_SERVER_ERROR
        if "not found" in err_text or "not exist" in err_text:
            http_status = status.HTTP_404_NOT_FOUND
        elif "invalid" in err_text or "required" in err_text:
            http_status = status.HTTP_400_BAD_REQUEST

        logger.error("GenerateAnswer failed: %s", result.error)
        return Response({"success": False, "error": result.error}, status=http_status)
