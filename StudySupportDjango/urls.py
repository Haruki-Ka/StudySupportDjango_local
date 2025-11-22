# StudySupportDjango/urls.py
from django.contrib import admin
from django.urls import path

from . import views
from knowledge_management.http.controllers.health_check import health
from knowledge_management.http.controllers.make_question_controller import make_question
from knowledge_management.http.controllers.slack_event_controller import slack_event

# 認証（クラスベース）
from knowledge_management.http.controllers.auth_controller import (
    RegisterController,
    LoginController,
    LogoutController,
    GetCurrentUserController,
)

# 投稿：作成は既存のクラスベースを使用
from knowledge_management.http.controllers.post_knowledge_controller import (
    PostKnowledgeController,
)

# 投稿：詳細/一覧/更新/削除
from knowledge_management.http.controllers.get_detail_controller import get_detail
from knowledge_management.http.controllers.list_knowledge_controller import (
    list_knowledge as get_knowledge_list,
)
from knowledge_management.http.controllers.update_post_controller import update_post
from knowledge_management.http.controllers.delete_post_controller import (
    DeletePostController,
)

# タグ（クラスベース：認証なしCRUD）
from knowledge_management.http.controllers.tags_controller import (
    TagCollectionView,
    TagDetailView,
)

urlpatterns = [
    # Health / simple endpoints
    path("api/health/", health, name="health"),
    path("api/hello/", views.hello, name="hello"),

    # Q&A / Slack
    path("api/make_question/", make_question, name="make_question"),
    path("api/slack_event/", slack_event, name="slack_event"),

    # 認証
    path("api/auth/register/", RegisterController.as_view(), name="register"),
    path("api/auth/login/",   LoginController.as_view(),   name="login"),
    path("api/auth/logout/",  LogoutController.as_view(),  name="logout"),
    path("api/auth/me/",      GetCurrentUserController.as_view(), name="current_user"),

    # 投稿（作成＝クラス、その他＝関数）
    path("api/post_knowledge/", PostKnowledgeController.as_view(), name="post_knowledge"),
    path("api/post/<str:post_id>/", get_detail, name="get_detail"),
    path("api/list_knowledge/", get_knowledge_list, name="get_knowledge_list"),
    path("api/post/<str:post_id>/update/", update_post, name="update_post"),
    path("api/post/<str:post_id>/delete/", DeletePostController.as_view(), name="delete_post"),

    # タグCRUD
    path("api/tags/", TagCollectionView.as_view(), name="tags-collection"),
    path("api/tags/<int:tag_id>/", TagDetailView.as_view(), name="tags-detail"),

    # Admin
    path("admin/", admin.site.urls),
]
