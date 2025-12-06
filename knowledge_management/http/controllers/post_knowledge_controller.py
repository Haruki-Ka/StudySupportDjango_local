from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..resources.post_knowledge_resource import PostKnowledgeResource
from ..usecases.post_knowledge_usecase import PostKnowledgeUseCase


class PostKnowledgeController(APIView):

    def post(self, request):
        try:
            # リクエストデータを取得
            title = request.data.get("title", "")
            # 互換性のため content または body のどちらでも受け付ける
            content = request.data.get("content", request.data.get("body", ""))
            # tag_ids または tags のどちらかを受け取る（互換性のため）
            tag_ids = request.data.get("tag_ids", request.data.get("tags", []))

            # ユースケースを実行
            usecase = PostKnowledgeUseCase()
            post_id = usecase.execute(request.user, title, content, tag_ids)

            # レスポンスを返す
            resource = PostKnowledgeResource()
            response = resource.parse_response(post_id)

            return Response({"response": response}, status=status.HTTP_200_OK)
        except Exception as e:
            import traceback
            print("=== PostKnowledge Error ===")
            print(f"Error type: {type(e).__name__}")
            print(f"Error message: {str(e)}")
            print("Traceback:")
            traceback.print_exc()
            print("==========================")
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
