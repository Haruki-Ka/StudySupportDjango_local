import logging

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from ..usecases.list_tags_usecase import ListTagsUseCase
from ..resources.list_tags_resource import ListTagsResource


logger = logging.getLogger(__name__)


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

            usecase = ListTagsUseCase()
            if active_param == "1":
                tags = usecase.execute(active_only=True)
            elif active_param == "0":
                # データベースレベルで無効なタグのみを取得
                tags = usecase.execute(inactive_only=True)
            else:
                tags = usecase.execute()

            # レスポンス整形
            resource = ListTagsResource()
            response = resource.parse_response(tags)

            return Response(response, status=status.HTTP_200_OK)

        except Exception as exc:
            logger.error(
                "Error fetching tags",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
