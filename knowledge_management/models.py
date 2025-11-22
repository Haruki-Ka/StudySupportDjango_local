# knowledge_management/models.py
import uuid
from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        # 既存DBが knowledge_management_category ならこれに合わせる
        db_table = 'knowledge_management_category'

    def __str__(self):
        return self.name


class SlackEvent(models.Model):
    event_id = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'slack_events'


class Tag(models.Model):
    id = models.AutoField(primary_key=True)
    tag_name = models.CharField(max_length=100, unique=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # あれば便利（無くても可）

    class Meta:
        db_table = 'knowledge_tag'
        ordering = ('display_order', 'id')

    def __str__(self):
        return f'{self.tag_name} (#{self.id})'


class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255, null=True, blank=True)
    content = models.TextField(null=True, blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    category = models.ForeignKey('Category', null=True, blank=True, on_delete=models.SET_NULL)
    view_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # ★ ここが肝：中間テーブルを “明示” して、あなたの knowledge_post_tag_map を使う
    tags = models.ManyToManyField(
        'Tag',
        related_name='posts',
        blank=True,
        through='PostTagMap',
    )

    class Meta:
        db_table = 'knowledge_posts'


class PostTagMap(models.Model):
    # DBのカラム名が post_id / tag_id になるよう明示（無くてもOKだが合わせておく）
    post = models.ForeignKey('Post', on_delete=models.CASCADE, db_column='post_id')
    tag = models.ForeignKey('Tag', on_delete=models.CASCADE, db_column='tag_id')

    class Meta:
        db_table = 'knowledge_post_tag_map'
        unique_together = (('post', 'tag'),)
