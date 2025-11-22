from __future__ import annotations
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from ..usecases.post_knowledge_usecase import PostKnowledgeUsecase


class PostKnowledgeController(APIView):
    permission_classes = [IsAuthenticated]  # ← Token必須

    def post(self, request):
        try:
            data = request.data
            # content > body の順に拾う
            title = data.get("title", "")
            content = data.get("content", data.get("body", ""))

            # タグは ID 配列で受ける（無ければ None）
            tag_ids = data.get("tag_ids")
            if tag_ids is not None and not isinstance(tag_ids, list):
                return Response({"error": "tag_ids must be a list of integers."},
                                status=status.HTTP_400_BAD_REQUEST)

            usecase = PostKnowledgeUsecase()
            result = usecase.execute(
                title=title,
                content=content,
                tag_ids=tag_ids,
                user_id=getattr(request.user, "id", None),
            )
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
