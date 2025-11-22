# knowledge_management/http/controllers/list_tags_controller.py
from django.http import JsonResponse
from knowledge_management.models import Tag


def list_tags(request):
    try:
        active_param = (request.GET.get("active") or "1").strip()
        qs = Tag.objects.all()
        if active_param in ("1", "true", "True"):
            qs = qs.filter(is_active=True)

        qs = qs.order_by("display_order", "id").values(
            "id", "tag_name", "display_order", "is_active"
        )
        return JsonResponse(list(qs), safe=False, status=200, json_dumps_params={"ensure_ascii": False})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500, json_dumps_params={"ensure_ascii": False})
