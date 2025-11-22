# knowledge_management/http/controllers/get_detail_controller.py
from uuid import UUID
import logging
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.forms.models import model_to_dict
from django.core.exceptions import ObjectDoesNotExist
from knowledge_management.models import Post

logger = logging.getLogger(__name__)


@require_http_methods(["GET"])
def get_detail(request, post_id: str):
    """
    GET /api/post/<uuid>/
    """
    try:
        # UUID validate
        _ = UUID(post_id)

        post = (
            Post.objects
            .select_related("author")     # nullable
            .prefetch_related("tags")     # M2M
            .get(id=post_id)
        )

        data = model_to_dict(
            post,
            fields=["id", "title", "content", "created_at", "updated_at"],
        )
        data["author"] = getattr(post.author, "username", None)
        data["tags"] = [{"id": t.id, "name": t.tag_name} for t in post.tags.all()]

        return JsonResponse(data, status=200, safe=False)

    except ValueError:
        return JsonResponse({"detail": "Invalid post id."}, status=400)
    except ObjectDoesNotExist:
        return JsonResponse({"detail": "Not found."}, status=404)
    except Exception as e:
        logger.exception("get_detail error: %s", e)
        return JsonResponse({"detail": "Internal Server Error"}, status=500)
