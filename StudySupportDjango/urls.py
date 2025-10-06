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
# from django.contrib import admin
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from knowledge_management.http.controllers.auth_controller import RegisterController, LoginController, LogoutController
from .views import UserProfileView, UserRegistrationView
from knowledge_management.http.controllers.make_question_controller import make_question
from knowledge_management.http.controllers.post_knowledge_controller import post_knowledge
from knowledge_management.http.controllers.get_detail_controller import get_detail
from knowledge_management.http.controllers.list_knowledge_controller import get_knowledge_list
from knowledge_management.http.controllers.delete_post_controller import delete_post_controller
from knowledge_management.http.controllers.update_post_controller import update_post
from knowledge_management.http.controllers.slack_event_controller import slack_event

from . import views

urlpatterns = [
    path('api/hello/', views.hello, name='hello'),
    path('api/make_question/', make_question, name='make_question'),
    path('api/post_knowledge/', post_knowledge, name='post_knowledge'),
    path('api/post/<str:post_id>/delete/', delete_post_controller, name='delete_post'),
    path('api/post/<str:post_id>/', get_detail, name='get_detail'),
    path('api/list_knowledge/', get_knowledge_list, name='get_knowledge_list'),
    path('api/post/<str:post_id>/update/', update_post, name='update_post'),
    path('api/slack_event/', slack_event, name='slack_event'),
    path('api/auth/register/', RegisterController.as_view(), name='register'),
    path('api/auth/login/', LoginController.as_view(), name='login'),
    path('api/auth/logout/', LogoutController.as_view(), name='logout'),
]
