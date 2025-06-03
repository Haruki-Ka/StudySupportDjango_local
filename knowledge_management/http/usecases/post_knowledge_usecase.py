from typing import List
from ..repositories.post_knowledge_repository import PostKnowledgeRepository
import uuid

class PostKnowledgeUseCase:
    def execute(self, title: str, content: str, tags: List[str]) -> uuid.UUID:
        tags_str = ",".join(tags)

        repository = PostKnowledgeRepository()
        return repository.create_post(title, content, tags_str)
