from knowledge_management.models import Post


class DeletePostRepository:
    def delete_by_id(self, post_id):
        deleted_count, _ = Post.objects.filter(id=post_id).delete()
        return deleted_count
