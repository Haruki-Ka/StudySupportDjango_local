from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from knowledge_management.models import Tag
from ..resources.list_tags_resource import ListTagsResource
from ..usecases.list_tags_usecase import ListTagsUseCase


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
                all_tags = usecase.execute(active_only=False)
                tags = [tag for tag in all_tags if not tag.is_active]
            else:
                tags = usecase.execute(active_only=False)

            resource = ListTagsResource()
            response = resource.parse_response(tags)
            return Response(response, status=status.HTTP_200_OK)
        except Exception as exc:  # pragma: no cover - logging only
            import traceback

            print("=== ListTags Error ===")
            print(f"Error type: {type(exc).__name__}")
            print(f"Error message: {exc}")
            print("Traceback:")
            traceback.print_exc()
            print("======================")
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

            display_order = request.data.get("display_order", 0)
            is_active = request.data.get("is_active", True)

            if Tag.objects.filter(tag_name=tag_name).exists():
                return Response(
                    {"error": "Tag already exists"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            tag = Tag.objects.create(
                tag_name=tag_name,
                display_order=display_order,
                is_active=is_active,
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
            import traceback

            print("=== CreateTag Error ===")
            print(f"Error type: {type(exc).__name__}")
            print(f"Error message: {exc}")
            print("Traceback:")
            traceback.print_exc()
            print("======================")
            return Response(
                {"error": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


__all__ = ["CreateTagController"]
