from typing import List
from knowledge_management.models import Tag


class TagRepository:
    def list_tags(self, active_only: bool) -> List[Tag]:
        qs = Tag.objects.all()
        if active_only:
            qs = qs.filter(is_active=True)
        return qs.order_by('display_order', 'tag_name')
