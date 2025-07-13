from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from ..usecases.get_knowledge_list_usecase import GetKnowledgeListUseCase
from ..resources.get_knowledge_list_resource import GetKnowledgeListResource


@csrf_exempt
def get_knowledge_list(request):
    if request.method != "GET":
        return JsonResponse({"error": "Invalid request method"}, status=405)

    try:
        # クエリパラメータ取得
        search_query = request.GET.get("search", "")
        tags_filter = request.GET.get("tags", "")
        page_param = request.GET.get("page", "1")

        try:
            page = int(page_param)
            if page < 1:
                page = 1
        except ValueError:
            return JsonResponse(
                {"error": "pageは1以上の整数で指定してください。"}, status=400
            )

        # ユースケース実行
        usecase = GetKnowledgeListUseCase()
        knowledge_list, pagination_info = usecase.execute(
            search_query=search_query,
            tags_filter=tags_filter,
            page=page,
        )

        # レスポンス整形
        resource = GetKnowledgeListResource()
        response = resource.parse_response(knowledge_list, pagination_info)

        return JsonResponse(response, status=200)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
