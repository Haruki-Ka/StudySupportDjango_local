from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from knowledge_management.models import Tag
from knowledge_management.http.usecases.create_tag_usecase import CreateTagUseCase
from knowledge_management.http.usecases.update_tag_usecase import UpdateTagUseCase
from knowledge_management.http.usecases.delete_tag_usecase import DeleteTagUseCase


class TagCollectionView(APIView):
    # ★ 完全公開（認証・権限チェックなし）
    authentication_classes: list = []
    permission_classes: list = []

    def get(self, request):
        active_param = (request.GET.get("active") or "").strip()
        q = (request.GET.get("q") or "").strip()

        qs = Tag.objects.all()
        if active_param in ("1", "true", "True"):
            qs = qs.filter(is_active=True)
        elif active_param in ("0", "false", "False"):
            qs = qs.filter(is_active=False)

        if q:
            qs = qs.filter(Q(tag_name__icontains=q))

        data = list(
            qs.order_by("display_order", "id").values("id", "tag_name", "display_order", "is_active")
        )
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        payload = request.data or {}
        uc = CreateTagUseCase()
        try:
            tag = uc.execute(
                tag_name=payload.get("tag_name", ""),
                display_order=payload.get("display_order", 0),
                is_active=payload.get("is_active", True),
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
        except ValueError as e:
            # 409相当（重複など）
            return Response({"error": str(e)}, status=status.HTTP_409_CONFLICT)


class TagDetailView(APIView):
    # ★ 完全公開（認証・権限チェックなし）
    authentication_classes: list = []
    permission_classes: list = []

    def patch(self, request, tag_id: int):
        payload = request.data or {}
        uc = UpdateTagUseCase()
        try:
            tag = uc.execute(
                tag_id=tag_id,
                tag_name=payload.get("tag_name"),
                display_order=payload.get("display_order"),
                is_active=payload.get("is_active"),
            )
            return Response(
                {
                    "id": tag.id,
                    "tag_name": tag.tag_name,
                    "display_order": tag.display_order,
                    "is_active": tag.is_active,
                },
                status=status.HTTP_200_OK,
            )
        except LookupError:
            return Response({"error": "not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, tag_id: int):
        uc = DeleteTagUseCase()
        try:
            uc.execute(tag_id=tag_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except LookupError:
            return Response({"error": "not found"}, status=status.HTTP_404_NOT_FOUND)
