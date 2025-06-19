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

        # limitとoffsetは整数として扱う（limit未指定なら全件取得）
        limit_param = request.GET.get("limit")
        offset_param = request.GET.get("offset", "0")

        try:
            limit = int(limit_param) if limit_param is not None else None
            offset = int(offset_param)
        except ValueError:
            return JsonResponse(
                {"error": "limitとoffsetは整数で指定してください。"}, status=400
            )

        # ユースケース実行
        usecase = GetKnowledgeListUseCase()
        knowledge_list = usecase.execute(
            search_query=search_query,
            tags_filter=tags_filter,
            limit=limit,
            offset=offset,
        )

        # レスポンス整形
        resource = GetKnowledgeListResource()
        response = resource.parse_response(knowledge_list)

        # 修正後（OpenAPIに一致する形）
        return JsonResponse(response, status=200)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
