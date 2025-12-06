from typing import List
from knowledge_management.models import Tag


class ListTagsUseCase:
    """
    タグ一覧取得ユースケース
    active_only=True の場合、is_active=True のタグのみ返す
    """

    def execute(self, active_only: bool = False) -> List[Tag]:
        qs = Tag.objects.all()
        if active_only:
            qs = qs.filter(is_active=True)
        return list(qs.order_by('display_order', 'id'))
