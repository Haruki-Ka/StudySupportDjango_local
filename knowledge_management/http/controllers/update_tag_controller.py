from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAdminUser
from django.db import IntegrityError
from knowledge_management.models import Tag


class UpdateTagController(APIView):
    """
    タグを更新または削除するコントローラー
    PATCH /api/tags/<id>/ - タグを更新（is_activeなど）
    DELETE /api/tags/<id>/ - タグを削除
    """
    permission_classes = [IsAdminUser]

    def patch(self, request, tag_id):
        """タグを更新（is_activeの変更など）"""
        if tag_id <= 0:
            return Response(
                {"error": "tag_id must be a positive integer"},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # is_activeを更新（1/0, true/false, True/False を受け付ける）
        if 'is_active' in request.data:
            is_active = request.data['is_active']
            if isinstance(is_active, bool):
                tag.is_active = is_active
            elif isinstance(is_active, int) and is_active in (0, 1):
                tag.is_active = bool(is_active)
            else:
                return Response(
                    {"error": "is_active must be a boolean or 0/1"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # display_orderを更新
        if 'display_order' in request.data:
            display_order = request.data['display_order']
            try:
                display_order = int(display_order)
            except (TypeError, ValueError):
                return Response(
                    {"error": "display_order must be an integer"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if display_order < 0 or display_order > 9999:
                return Response(
                    {"error": "display_order must be between 0 and 9999"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            tag.display_order = display_order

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
            tag.tag_name = tag_name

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
        if tag_id <= 0:
            return Response(
                {"error": "tag_id must be a positive integer"},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # 依存関係チェック（投稿/質問で使用中なら409）
        posts_using = tag.posts.count()
        questions_using = tag.questions.count()
        if posts_using or questions_using:
            return Response(
                {
                    "error": "Tag is in use and cannot be deleted",
                    "posts_referencing": posts_using,
                    "questions_referencing": questions_using,
                },
                status=status.HTTP_409_CONFLICT,
            )

        tag.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
