from django.db import transaction

from knowledge_management.http.repositories.like_repository import LikeRepository


class LikeUseCase:

    def __init__(self, like_repository:LikeRepository):
        self.like_repository = like_repository

    @transaction.atomic
    def toggle_like(self, user, post_id):
        return self.like_repository.toggle_like(user, post_id)
