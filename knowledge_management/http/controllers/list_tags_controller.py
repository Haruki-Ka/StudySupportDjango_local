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
            # クエリパラメータ取得：active=1(有効), active=0(無効), 無指定(全件)
            active_param = request.GET.get("active", "")

            # 全タグを取得してから条件でフィルタリング
            usecase = ListTagsUseCase()
            if active_param == "1":
                tags = usecase.execute(active_only=True)
            elif active_param == "0":
                # 無効なタグのみを取得するため、全タグ取得後に手動フィルタリング
                all_tags = usecase.execute(active_only=False)
                tags = [t for t in all_tags if not t.is_active]
            else:
                tags = usecase.execute(active_only=False)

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
