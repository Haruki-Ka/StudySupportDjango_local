from ..repositories.post_knowledge_repository import PostKnowledgeRepository
import uuid


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()

    def execute(self, user_id: int, title: str, content: str, tags: str) -> uuid.UUID:
        tags_str = ",".join(tags)

        return self.repository.create_post(user_id, title, content, tags_str)
