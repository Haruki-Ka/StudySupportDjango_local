from django.db import transaction
from knowledge_management.models import Tag


class DeleteTagUseCase:
    """
    指定idのタグを削除。
    - 存在しない場合は LookupError
    """

    @transaction.atomic
    def execute(self, tag_id: int) -> None:
        deleted, _ = Tag.objects.filter(id=tag_id).delete()
        if deleted == 0:
            raise LookupError("tag not found")
