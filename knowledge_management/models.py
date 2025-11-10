import uuid
from django.conf import settings
from django.db import models
from django.db.models import Manager
from django.contrib.auth.models import User


class Post(models.Model):
    objects: Manager = models.Manager()
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255, null=True, blank=True)
    content = models.TextField(null=True, blank=True)
    author = models.ForeignKey(
        "auth.User", null=True, blank=True, on_delete=models.SET_NULL
    )
    category = models.ForeignKey(
        "Category", null=True, blank=True, on_delete=models.SET_NULL
    )
    tags = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "knowledge_posts"


class Category(models.Model):
    name = models.CharField(max_length=100)


class SlackEvent(models.Model):
    event_id = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'slack_events'


class Question(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255, null=True, blank=True)
    body = models.TextField(null=True, blank=True)
    author = models.ForeignKey('auth.User', null=True, blank=True, on_delete=models.SET_NULL)
    tags = models.CharField(max_length=255, null=True, blank=True)
    view_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'knowledge_questions'


class Like(models.Model):
    objects: Manager = None
    post = models.ForeignKey("Post", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "post")
        db_table = "knowledge_likes"

    def __str__(self):
        return f"{self.user.username} liked {self.post.title}"


class PostActionLog(models.Model):
    ACTION_CHOICES = [
        ("create", "作成"),
        ("update", "更新"),
        ("delete", "削除"),
        ("view", "閲覧"),
    ]

    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "post_action_logs"


class Like(models.Model):
    objects: Manager = None
    post = models.ForeignKey("Post", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "post")
        db_table = "knowledge_likes"

    def __str__(self):
        return f"{self.user.username} liked {self.post.title}"
