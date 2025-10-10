from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..resources.post_knowledge_resource import PostKnowledgeResource
from ..usecases.post_knowledge_usecase import PostKnowledgeUseCase


class PostKnowledgeController(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # リクエストデータを取得
            title = request.data.get("title", "")
            content = request.data.get("body", "")
            tags = request.data.get("tags", [])

            # ユースケースを実行
            usecase = PostKnowledgeUseCase()
            post_id = usecase.execute(request.user.id, title, content, tags)

            # レスポンスを返す
            resource = PostKnowledgeResource()
            response = resource.parse_response(post_id)

            return Response({"response": response}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
