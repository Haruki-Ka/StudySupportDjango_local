import logging

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..usecases.get_knowledge_list_usecase import GetKnowledgeListUseCase
from ..resources.get_knowledge_list_resource import GetKnowledgeListResource


logger = logging.getLogger(__name__)


class ListKnowledgeController(APIView):

    def get(self, request):
        try:
            # クエリパラメータ取得
            search_query = request.GET.get("search", "")
            tags_filter = request.GET.get("tags", "")
            page_param = request.GET.get("page", "1")
            sort = request.GET.get("sort", "date")

            # ソート値の検証
            if sort not in ("likes", "date"):
                return Response(
                    {"error": "sort は 'likes' または 'date' で指定してください。"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            try:
                page = int(page_param)
                if page < 1:
                    page = 1
            except ValueError:
                return Response(
                    {"error": "pageは1以上の整数で指定してください。"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ユースケース実行
            usecase = GetKnowledgeListUseCase()
            knowledge_list, pagination_info = usecase.execute(
                search_query=search_query,
                tags_filter=tags_filter,
                page=page,
                sort=sort,
            )

            # レスポンス整形
            resource = GetKnowledgeListResource()
            response = resource.parse_response(knowledge_list, pagination_info)

            return Response(response, status=status.HTTP_200_OK)

        except Exception as exc:
            logger.error(
                "Error fetching knowledge list",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
