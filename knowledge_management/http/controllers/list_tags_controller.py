from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from ..usecases.list_tags_usecase import ListTagsUseCase
from ..resources.list_tags_resource import ListTagsResource


class ListTagsController(APIView):
    """
    タグ一覧取得API
    GET /api/tags/?active=1 -> アクティブなタグのみ
    GET /api/tags/ -> 全タグ
    認証不要
    """
    permission_classes = [AllowAny]

    def get(self, request):
        try:
            # クエリパラメータ取得
            active_param = request.GET.get("active", "")
            active_only = active_param == "1"

            # ユースケース実行
            usecase = ListTagsUseCase()
            tags = usecase.execute(active_only=active_only)

            # レスポンス整形
            resource = ListTagsResource()
            response = resource.parse_response(tags)

            return Response(response, status=status.HTTP_200_OK)

        except Exception as e:
            import traceback
            print("=== ListTags Error ===")
            print(f"Error type: {type(e).__name__}")
            print(f"Error message: {str(e)}")
            print("Traceback:")
            traceback.print_exc()
            print("======================")
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
