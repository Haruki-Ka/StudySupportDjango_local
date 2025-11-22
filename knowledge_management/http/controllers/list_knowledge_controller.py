# knowledge_management/http/controllers/list_knowledge_controller.py
from django.http import JsonResponse
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q, Prefetch
from django.views.decorators.http import require_http_methods
from knowledge_management.models import Post, Tag

PAGE_SIZE = 10


@require_http_methods(["GET"])
def list_knowledge(request):
    try:
        search = (request.GET.get("search") or "").strip()
        tags_param = (request.GET.get("tags") or "").strip()
        try:
            page = int(request.GET.get("page") or "1")
            if page < 1:
                page = 1
        except ValueError:
            return JsonResponse({"error": "pageは1以上の整数で指定してください。"}, status=400)

        qs = (
            Post.objects.all()
            .prefetch_related(Prefetch("tags", queryset=Tag.objects.only("id", "tag_name")))
            .order_by("-created_at")
        )

        if search:
            qs = qs.filter(Q(title__icontains=search) | Q(content__icontains=search))

        if tags_param:
            raw = [x.strip() for x in tags_param.split(",") if x.strip()]
            ids = [int(x) for x in raw if x.isdigit()]
            names = [x for x in raw if not x.isdigit()]
            q = Q()
            if ids:
                q |= Q(tags__id__in=ids)
            if names:
                q |= Q(tags__tag_name__in=names)
            if q:
                qs = qs.filter(q).distinct()

        paginator = Paginator(qs, PAGE_SIZE)
        try:
            page_obj = paginator.page(page)
        except EmptyPage:
            page = paginator.num_pages or 1
            page_obj = paginator.page(page)

        def serialize(p: Post):
            return {
                "id": str(p.id),
                "title": p.title or "",
                "content": p.content or "",
                "tags": [{"id": t.id, "name": t.tag_name} for t in p.tags.all()],
                "created_at": p.created_at.isoformat() if p.created_at else None,
                "updated_at": p.updated_at.isoformat() if p.updated_at else None,
            }

        items = [serialize(p) for p in page_obj.object_list]
        payload = {
            "items": items,
            "list": items,        # 互換キー
            "results": items,     # 互換キー
            "page": page,
            "page_size": PAGE_SIZE,
            "total": paginator.count,
            "count": paginator.count,     # 互換キー
            "total_pages": paginator.num_pages,
        }
        return JsonResponse(payload, status=200, json_dumps_params={"ensure_ascii": False})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500, json_dumps_params={"ensure_ascii": False})


# 旧名互換
def get_knowledge_list(request):
    return list_knowledge(request)
