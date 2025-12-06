from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAdminUser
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
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # is_activeを更新
        if 'is_active' in request.data:
            tag.is_active = request.data['is_active']

        # display_orderを更新
        if 'display_order' in request.data:
            tag.display_order = request.data['display_order']

        # tag_nameを更新
        if 'tag_name' in request.data:
            tag.tag_name = request.data['tag_name']

        tag.save()
        return Response({
            "id": tag.id,
            "tag_name": tag.tag_name,
            "display_order": tag.display_order,
            "is_active": tag.is_active
        }, status=status.HTTP_200_OK)

    def delete(self, request, tag_id):
        """タグを削除"""
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            return Response(
                {"error": "Tag not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        tag.delete()
        return Response(
            {"message": "Tag deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
