from django.contrib.auth.models import User

from knowledge_management.http.services.action_log_service import ActionLogService
from ..repositories.update_post_repository import UpdatePostRepository


class UpdatePostUseCase:
    def __init__(self):
        self.repo = UpdatePostRepository()

    def execute(self, post_id, user: User, title=None, content=None, tags=None):
        post = self.repo.get_by_id(post_id)
        if not post:
            raise ValueError(
                f"Post id={post_id} not found"
            )  # ←ここで 404 用にエラー投げる

        if title is not None:
            post.title = title
        if content is not None:
            post.content = content

        self.repo.save(post)

        if tags is not None:
            # ManyToMany なので save 後に set
            post.tags.set(tags)

        ActionLogService.log_update_action(user, post)
        return post
