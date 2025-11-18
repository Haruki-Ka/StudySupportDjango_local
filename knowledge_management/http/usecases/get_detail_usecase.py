from django.contrib.auth.models import User
from knowledge_management.models import Post
from ..repositories.get_detail_repository import GetDetailRepository
from knowledge_management.http.services.action_log_service import ActionLogService


class GetDetailUseCase:
    def execute(self, post_id: str, user: User) -> Post:
        repository = GetDetailRepository()
        post = repository.get_detail(post_id)

        ActionLogService.log_view_action(user, post)

        return post
