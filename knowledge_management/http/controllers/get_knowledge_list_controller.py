# knowledge_management/controllers/get_knowledge_list_controller.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from knowledge_management.http.usecases.get_knowledge_list_usecase import (
    GetKnowledgeListUseCase,
)


class GetKnowledgeListView(APIView):
    usecase = GetKnowledgeListUseCase()

    def get(self, request, *args, **kwargs):
        search = (request.GET.get("search") or "").strip()
        tags_raw = (request.GET.get("tags") or "").strip()
        page_str = (request.GET.get("page") or "1").strip()

        try:
            page = int(page_str)
        except ValueError:
            page = 1

        # UseCase は tags をカンマ区切り文字列で受け取れる実装なのでそのまま渡してOK
        items, pagination = self.usecase.execute(
            search_query=search,
            tags_filter=tags_raw,
            page=page,
        )
        return Response({"items": items, "pagination": pagination}, status=status.HTTP_200_OK)
