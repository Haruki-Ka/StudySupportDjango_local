from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from ..resources.update_post_resource import UpdatePostResource
from ..usecases.update_post_usecase import UpdatePostUseCase


@csrf_exempt
def update_post(request, post_id):
    if request.method not in ("PUT", "PATCH"):
        return JsonResponse({"error": "Invalid request method"}, status=400)

    try:
        payload = json.loads(request.body or "{}")

        usecase = UpdatePostUseCase()
        updated_post = usecase.execute(
            post_id=post_id,
            title=payload.get("title"),
            content=payload.get("content"),
            tags=payload.get("tags"),
        )

        resource = UpdatePostResource()
        return JsonResponse(
            {"response": resource.parse_response(updated_post)}, status=200
        )

    except ValueError as ve:
        return JsonResponse({"error": str(ve)}, status=404)  # 投稿がなかった場合など
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
