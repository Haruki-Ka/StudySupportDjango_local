from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from knowledge_management.http.usecases.delete_post_usecase import DeletePostUseCase


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_post_controller(request, post_id):
    try:
        usecase = DeletePostUseCase()
        deleted_count = usecase.execute(post_id)

        return JsonResponse(
            {
                "success": True,
                "deleted_count": deleted_count,
                "message": f"{deleted_count} 件の投稿を削除しました。",
            },
            status=200,
        )

    except ValueError as ve:
        return JsonResponse({"success": False, "error": str(ve)}, status=404)

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)
