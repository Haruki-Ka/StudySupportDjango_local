from typing import List, Dict
from knowledge_management.models import Tag


class ListTagsResource:
    """
    タグ一覧レスポンス整形
    FE側が期待する形式: [{id: number, tag_name: string, active: boolean}, ...]
    """

    def parse_response(self, tags: List[Tag]) -> List[Dict]:
        return [
            {
                "id": tag.id,
                "tag_name": tag.tag_name,
                "active": tag.is_active,
            }
            for tag in tags
        ]
