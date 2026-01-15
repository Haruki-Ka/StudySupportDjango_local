from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
import logging
from django.db import IntegrityError

from knowledge_management.models import Tag
from ..resources.list_tags_resource import ListTagsResource
from ..usecases.list_tags_usecase import ListTagsUseCase
from ..validators.tag_validators import validate_is_active, validate_display_order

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
            raw_display_order = request.data.get("display_order", 0)
            try:
                display_order = validate_display_order(raw_display_order)
            except ValueError as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Validate is_active (accept bool or 0/1)
            raw_is_active = request.data.get("is_active", True)
            try:
                is_active = validate_is_active(raw_is_active)
            except ValueError as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            try:
                tag = Tag.objects.create(
                    tag_name=tag_name,
                    display_order=display_order,
                    is_active=is_active,
                )
            except IntegrityError as e:
                logger.error(f"IntegrityError creating tag '{tag_name}': {str(e)}")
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
