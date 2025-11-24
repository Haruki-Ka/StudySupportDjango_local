from django.db import transaction
from knowledge_management.models import Tag


class DeleteTagUseCase:
    @transaction.atomic
    def execute(self, *, tag_id: int) -> None:
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            raise LookupError("not found")
        tag.delete()
