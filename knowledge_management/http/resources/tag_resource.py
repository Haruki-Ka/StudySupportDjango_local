from typing import List, Dict
from knowledge_management.models import Tag


class TagResource:
    """単体の Tag を dict に整形"""
    def to_dict(self, tag: Tag) -> Dict:
        return {
            "id": tag.id,
            "tag_name": tag.tag_name,
            "display_order": tag.display_order,
            "is_active": tag.is_active,
            "created_at": tag.created_at.isoformat() if getattr(tag, "created_at", None) else None,
            "updated_at": tag.updated_at.isoformat() if getattr(tag, "updated_at", None) else None,
        }


class TagListResource:
    """Tag のリストを配列に整形（既存の一覧API互換）"""
    def parse_response(self, tags: List[Tag]) -> List[Dict]:
        return [
            {
                "id": t.id,
                "tag_name": t.tag_name,
                "display_order": t.display_order,
                "is_active": t.is_active,
            }
            for t in tags
        ]
