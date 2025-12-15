from typing import List, Dict
from knowledge_management.models import Tag


class ListTagsResource:
    """
    タグ一覧レスポンス整形
    FE側が期待する形式: [{id: number, tag_name: string, display_order: number, is_active: boolean}, ...]
    """

    def parse_response(self, tags: List[Tag]) -> List[Dict]:
        return [
            {
                "id": tag.id,
                "tag_name": tag.tag_name,
                "display_order": tag.display_order,
                "is_active": tag.is_active,
            }
            for tag in tags
        ]
