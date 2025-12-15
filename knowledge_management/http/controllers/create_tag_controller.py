from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
import logging
from django.db import IntegrityError

from knowledge_management.models import Tag
from ..resources.list_tags_resource import ListTagsResource
from ..usecases.list_tags_usecase import ListTagsUseCase

logger = logging.getLogger(__name__)


class CreateTagController(APIView):
    """タグ一覧取得および作成 API."""

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAdminUser()]

    def get(self, request):
        """タグ一覧を取得する."""
        try:
            active_param = request.GET.get("active", "")

            usecase = ListTagsUseCase()
            if active_param == "1":
                tags = usecase.execute(active_only=True)
            elif active_param == "0":
                tags = usecase.execute(inactive_only=True)
            else:
                tags = usecase.execute()

            resource = ListTagsResource()
            response = resource.parse_response(tags)
            return Response(response, status=status.HTTP_200_OK)
        except Exception as exc:  # pragma: no cover - logging only
            logger.error(
                "Error fetching tags",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def post(self, request):
        """新しいタグを作成する."""
        try:
            tag_name = request.data.get("tag_name", "").strip()
            if not tag_name:
                return Response(
                    {"error": "tag_name is required"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Validate display_order is an integer
            display_order = request.data.get("display_order", 0)
            try:
                display_order = int(display_order)
            except (ValueError, TypeError):
                return Response(
                    {"error": "display_order must be an integer"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if display_order < 0 or display_order > 9999:
                return Response(
                    {"error": "display_order must be between 0 and 9999"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Validate is_active (accept bool or 0/1)
            is_active = request.data.get("is_active", True)
            if isinstance(is_active, bool):
                pass
            elif isinstance(is_active, int) and is_active in (0, 1):
                is_active = bool(is_active)
            else:
                return Response(
                    {"error": "is_active must be a boolean or 0/1"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            try:
                tag = Tag.objects.create(
                    tag_name=tag_name,
                    display_order=display_order,
                    is_active=is_active,
                )
            except IntegrityError:
                return Response(
                    {"error": f"Tag with name '{tag_name}' already exists"},
                    status=status.HTTP_409_CONFLICT,
                )

            return Response(
                {
                    "id": tag.id,
                    "tag_name": tag.tag_name,
                    "display_order": tag.display_order,
                    "is_active": tag.is_active,
                },
                status=status.HTTP_201_CREATED,
            )
        except Exception as exc:  # pragma: no cover - logging only
            logger.error(
                "Error creating tag",
                exc_info=True,
                extra={"error_type": type(exc).__name__}
            )
            return Response(
                {"error": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


__all__ = ["CreateTagController"]
