from typing import Optional
from django.db import transaction
from knowledge_management.models import Tag


class CreateTagUseCase:
    """
    タグを新規作成する。
    - tag_name: 必須・前後空白トリム、空はエラー
    - 同名重複は 409 相当として ValueError を投げる
    - display_order 未指定は 0
    - is_active 未指定は True
    """

    @transaction.atomic
    def execute(
        self,
        tag_name: str,
        display_order: Optional[int] = 0,
        is_active: Optional[bool] = True,
    ) -> Tag:
        name = (tag_name or "").strip()
        if not name:
            raise ValueError("tag_name is required")

        if Tag.objects.filter(tag_name=name).exists():
            raise ValueError("tag_name already exists")

        order = int(display_order or 0)
        active = bool(is_active) if is_active is not None else True

        tag = Tag.objects.create(
            tag_name=name,
            display_order=order,
            is_active=active,
        )
        return tag
