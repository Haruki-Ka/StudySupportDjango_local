from typing import Optional
from django.db import transaction
from knowledge_management.models import Tag


class UpdateTagUseCase:
    """
    タグの部分更新を行う（PATCH相当）。
    - 指定idが存在しない場合は LookupError
    - tag_name を変更する場合、同名重複は ValueError
    """

    @transaction.atomic
    def execute(
        self,
        tag_id: int,
        tag_name: Optional[str] = None,
        display_order: Optional[int] = None,
        is_active: Optional[bool] = None,
    ) -> Tag:
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            raise LookupError("tag not found")

        if tag_name is not None:
            name = tag_name.strip()
            if not name:
                raise ValueError("tag_name is required")
            if Tag.objects.filter(tag_name=name).exclude(id=tag_id).exists():
                raise ValueError("tag_name already exists")
            tag.tag_name = name

        if display_order is not None:
            tag.display_order = int(display_order)

        if is_active is not None:
            tag.is_active = bool(is_active)

        tag.save(update_fields=["tag_name", "display_order", "is_active"])
        return tag
