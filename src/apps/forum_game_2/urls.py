# apps/forum/urls.py

from django.urls import path
from .views import chat

urlpatterns = [
    path("", chat, name="forum_chat"),
]
