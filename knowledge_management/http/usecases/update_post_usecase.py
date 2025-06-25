from ..repositories.update_post_repository import UpdatePostRepository


class UpdatePostUseCase:
    def __init__(self):
        self.repo = UpdatePostRepository()

    def execute(self, post_id, title=None, content=None, tags=None):
        post = self.repo.get_by_id(post_id)
        if not post:
            raise ValueError(
                f"Post id={post_id} not found"
            )  # ←ここで 404 用にエラー投げる

        if title is not None:
            post.title = title
        if content is not None:
            post.content = content
        if tags is not None:
            if isinstance(tags, list):
                post.tags = ",".join(tags)  # カンマ区切り文字列にする
            else:
                post.tags = tags  # 既に文字列ならそのまま

        self.repo.save(post)
        return post
