from knowledge_management.models import Post
from ..repositories.get_detail_repository import GetDetailRepository


class GetDetailUseCase:
    def execute(self, post_id: str) -> Post:
        repository = GetDetailRepository()
        return repository.get_detail(post_id)
