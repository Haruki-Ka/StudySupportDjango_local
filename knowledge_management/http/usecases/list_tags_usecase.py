from ..repositories.tag_repository import TagRepository


class ListTagsUseCase:
    def __init__(self, repo: TagRepository | None = None):
        self.repo = repo or TagRepository()

    def execute(self, active_only: bool):
        return self.repo.list_tags(active_only=active_only)
