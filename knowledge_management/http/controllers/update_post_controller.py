# knowledge_management/http/controllers/update_post_controller.py
# -*- coding: utf-8 -*-
import json
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from ..usecases.update_post_usecase import UpdatePostUseCase


@csrf_exempt
@require_http_methods(["PATCH", "PUT"])
def update_post(request, post_id: str):
    try:
        # JSON ボディ
        try:
            body = json.loads(request.body.decode("utf-8") or "{}")
        except Exception:
            body = {}

        title = body.get("title")
        content = body.get("content")

        # tag_ids は「list[int]」のみ許可
        tag_ids = body.get("tag_ids", None)
        if tag_ids is not None and not isinstance(tag_ids, list):
            return JsonResponse(
                {"error": "tag_ids must be a list of integers."},
                status=400,
            )

        usecase = UpdatePostUseCase()
        post = usecase.execute(
            post_id=post_id,
            title=title,
            content=content,
            tag_ids=tag_ids,
        )

        return JsonResponse(
            {
                "success": True,
                "post": {
                    "id": str(post.id),
                    "title": post.title,
                    "content": post.content,
                    "tags": [
                        {"id": t.id, "name": getattr(t, "tag_name", "")}
                        for t in post.tags.all()
                    ],
                },
            },
            status=200,
        )

    except ValueError as e:
        return JsonResponse({"error": str(e)}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
