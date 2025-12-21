from typing import List
from knowledge_management.models import Tag


class ListTagsUseCase:
    """
    タグ一覧取得ユースケース
    active_only=True の場合、is_active=True のタグのみ返す
    inactive_only=True の場合、is_active=False のタグのみ返す
    両方False の場合、すべてのタグを返す（同時にTrueは指定不可）
    """

    def execute(self, active_only: bool = False, inactive_only: bool = False) -> List[Tag]:
        qs = Tag.objects.all()
        if active_only and inactive_only:
            raise ValueError("active_only and inactive_only cannot both be True")
        if active_only:
            qs = qs.filter(is_active=True)
        elif inactive_only:
            qs = qs.filter(is_active=False)
        return list(qs.order_by('display_order', 'id'))
