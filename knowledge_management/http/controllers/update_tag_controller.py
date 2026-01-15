from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAdminUser
from django.db import IntegrityError
from knowledge_management.models import Tag
from ..validators.tag_validators import validate_is_active, validate_display_order


class UpdateTagController(APIView):
    """
    タグを更新または削除するコントローラー
    PATCH /api/tags/<id>/ - タグを更新（is_activeなど）
    DELETE /api/tags/<id>/ - タグを削除
    """
    permission_classes = [IsAdminUser]

    def patch(self, request, tag_id):
        """タグを更新（is_activeの変更など)"""
        # Django URL <int:tag_id> already validates positive integer, no need for <= 0 check
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Track if any changes were made
        has_changes = False

        # is_activeを更新（1/0, true/false, True/False を受け付ける）
        if 'is_active' in request.data:
            try:
                new_is_active = validate_is_active(request.data['is_active'])
                if tag.is_active != new_is_active:
                    tag.is_active = new_is_active
                    has_changes = True
            except ValueError as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # display_orderを更新
        if 'display_order' in request.data:
            try:
                new_display_order = validate_display_order(request.data['display_order'])
                if tag.display_order != new_display_order:
                    tag.display_order = new_display_order
                    has_changes = True
            except ValueError as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # tag_nameを更新
        if 'tag_name' in request.data:
            tag_name = (request.data['tag_name'] or "").strip()
            if not tag_name:
                return Response(
                    {"error": "tag_name cannot be empty"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            # 同名タグの重複チェック
            if Tag.objects.filter(tag_name=tag_name).exclude(id=tag.id).exists():
                return Response(
                    {"error": f"Tag with name '{tag_name}' already exists"},
                    status=status.HTTP_409_CONFLICT
                )
            if tag.tag_name != tag_name:
                tag.tag_name = tag_name
                has_changes = True

        # Validate that at least one field was provided
        if not has_changes and not any(key in request.data for key in ['is_active', 'display_order', 'tag_name']):
            return Response(
                {"error": "At least one field ('is_active', 'display_order', or 'tag_name') must be provided for update."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Only save if changes were made
        if has_changes:
            try:
                tag.save()
            except IntegrityError:
                return Response(
                    {"error": f"Tag with name '{tag.tag_name}' already exists"},
                    status=status.HTTP_409_CONFLICT
                )
        return Response({
            "id": tag.id,
            "tag_name": tag.tag_name,
            "display_order": tag.display_order,
            "is_active": tag.is_active
        }, status=status.HTTP_200_OK)

    def delete(self, request, tag_id):
        """タグを削除"""
        # Django URL <int:tag_id> already validates positive integer
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # 依存関係チェック（投稿/質問で使用中なら409）
        posts_count = tag.posts.count()
        questions_count = tag.questions.count()
        if posts_count or questions_count:
            return Response(
                {
                    "error": "Tag is in use and cannot be deleted",
                    "posts_referencing": posts_count,
                    "questions_referencing": questions_count,
                },
                status=status.HTTP_409_CONFLICT,
            )

        tag.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
