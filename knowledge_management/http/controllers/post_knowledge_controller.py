import logging

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from ..resources.post_knowledge_resource import PostKnowledgeResource
from ..usecases.post_knowledge_usecase import PostKnowledgeUseCase


logger = logging.getLogger(__name__)


class PostKnowledgeController(APIView):

    def post(self, request):
        try:
            # リクエストデータを取得
            title = request.data.get("title", "")
            
            # content と body の両方が提供されていないかチェック
            if "content" in request.data and "body" in request.data:
                return Response(
                    {"error": "Cannot specify both 'content' and 'body'. Use 'content'."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            content = request.data.get("content", request.data.get("body", ""))
            
            # tag_ids と tags の両方が提供されていないかチェック
            if "tag_ids" in request.data and "tags" in request.data:
                return Response(
                    {"error": "Cannot specify both 'tag_ids' and 'tags'. Use 'tag_ids'."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            tag_ids = request.data.get("tag_ids", request.data.get("tags", []))

            # ユースケースを実行
            usecase = PostKnowledgeUseCase()
            post_id = usecase.execute(request.user, title, content, tag_ids)

            # レスポンスを返す
            resource = PostKnowledgeResource()
            response = resource.parse_response(post_id)

            return Response({"response": response}, status=status.HTTP_200_OK)
        except ValueError as exc:
            return Response({"error": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError as exc:
            return Response({"error": f"Database conflict: {str(exc)}"}, status=status.HTTP_409_CONFLICT)
        except Exception as exc:
            logger.error(
                "Error creating knowledge post",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
