# knowledge_management/http/usecases/update_post_usecase.py
# -*- coding: utf-8 -*-
class UpdatePostUseCase:
    def execute(self, post_id: str, title: str | None, content: str | None, tag_ids: list[int] | None):
        from knowledge_management.models import Post, Tag

        # 投稿を取得
        post = Post.objects.filter(id=post_id).first()
        if not post:
            raise ValueError("Post not found")

        # タイトル・本文更新（None の場合は据え置き）
        if title is not None:
            post.title = title
        if content is not None:
            post.content = content
        post.save()

        # タグ更新（tag_ids が指定された場合のみ）
        if tag_ids is not None:
            tags = list(Tag.objects.filter(id__in=tag_ids))
            # M2M のみを使用して管理する（フォールバック削除）
            post.tags.set(tags)
            post.save()

        return post
