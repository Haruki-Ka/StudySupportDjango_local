from knowledge_management.http.repositories.delete_post_repository import (
    DeletePostRepository,
)


class DeletePostUseCase:
    def __init__(self):
        self.repository = DeletePostRepository()

    def execute(self, post_id):
        deleted_count = self.repository.delete_by_id(post_id)
        if deleted_count == 0:
            raise ValueError("該当する投稿が見つかりません。")
        return deleted_count
