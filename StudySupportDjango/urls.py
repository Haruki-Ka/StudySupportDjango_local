"""
URL configuration for StudySupportDjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from django.contrib import admin

from knowledge_management.http.controllers.auth_controller import (
    RegisterController, LoginController, LogoutController, GetCurrentUserController
)
from knowledge_management.http.controllers.delete_post_controller import (
    DeletePostController,
)
from knowledge_management.http.controllers.get_dashboard_controller import (
    GetDashboardController,
)
from knowledge_management.http.controllers.get_detail_controller import (
    GetDetailController,
)
from knowledge_management.http.controllers.list_knowledge_controller import (
    ListKnowledgeController,
)
from knowledge_management.http.controllers.make_question_controller import make_question
from knowledge_management.http.controllers.post_knowledge_controller import (
    PostKnowledgeController,
)
from knowledge_management.http.controllers.slack_event_controller import slack_event
from knowledge_management.http.controllers.update_post_controller import (
    UpdatePostController,
)
from knowledge_management.http.controllers.health_check import health
from knowledge_management.http.controllers.send_email_view import SendEmailView
from knowledge_management.http.controllers.post_question_controller import PostQuestionController
from knowledge_management.http.controllers.like_toggle_controller import toggle_like
from knowledge_management.http.controllers.list_question_conroller import ListQuestionController
from knowledge_management.http.controllers.knowledge_qa_query_controller import KnowledgeQAQueryController
from knowledge_management.http.controllers.create_tag_controller import CreateTagController
from knowledge_management.http.controllers.update_tag_controller import UpdateTagController
from . import views
from knowledge_management.http.controllers.list_user_controller import UserListController

urlpatterns = [
    # ------------------------------
    # ユーティリティ / テスト
    # ------------------------------
    path('api/hello/', views.hello, name='hello'),
    path('api/health/', health, name='health'),
    path('admin/', admin.site.urls),
    # ------------------------------
    # 認証 (Auth)
    # ------------------------------
    path('api/auth/register/', RegisterController.as_view(), name='register'),
    path('api/auth/login/', LoginController.as_view(), name='login'),
    path('api/auth/logout/', LogoutController.as_view(), name='logout'),
    path("api/post/<str:post_id>/", GetDetailController.as_view(), name="get_detail"),
    path("api/auth/me/", GetCurrentUserController.as_view(), name="current_user"),

    # ------------------------------
    # ナレッジ / 投稿 (Knowledge / Post CRUD)
    # ------------------------------
    path(
        "api/post_knowledge/", PostKnowledgeController.as_view(), name="post_knowledge"
    ),
    path(
        "api/list_knowledge/",
        ListKnowledgeController.as_view(),
        name="get_knowledge_list",
    ),
    path(
        "api/post/<str:post_id>/update/",
        UpdatePostController.as_view(),
        name="update_post",
    ),
    path(
        "api/post/<str:post_id>/delete/",
        DeletePostController.as_view(),
        name="delete_post",
    ),
    path('api/toggle/like/', toggle_like, name='toggle_like'),

    # ------------------------------
    # 通知 / メール (Notifications)
    # ------------------------------
    path("api/emails/send/", SendEmailView.as_view(), name="send_email"),

    # ------------------------------
    # 質問 (Questions / Q&A)
    # ------------------------------
    path('api/questions/', PostQuestionController.as_view(), name='post-question'),
    path('api/make_question/', make_question, name='make_question'),
    path('api/questions/list/', ListQuestionController.as_view(), name='list_questions'),

    # ------------------------------
    # タグ (Tags)
    # ------------------------------
    path('api/tags/', CreateTagController.as_view(), name='tags'),
    path('api/tags/<int:tag_id>/', UpdateTagController.as_view(), name='tag_detail'),

    # ------------------------------
    # 管理者ダッシュボード (Dashboard)
    # ------------------------------
    path("api/dashboard/", GetDashboardController.as_view(), name="dashboard"),
    path("api/users/", UserListController.as_view(), name="user_list"),

    # ------------------------------
    # RAG (Dashboard)
    # ------------------------------
    path("api/knowledge-qa/queries/", KnowledgeQAQueryController.as_view(), name="knowledge_qa_query"),


    # ------------------------------
    # 外部イベント / Webhook
    # ------------------------------
    path('api/slack_event/', slack_event, name='slack_event'),
]
