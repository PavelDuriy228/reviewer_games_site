from django.urls import path
from .views import all_comments, add_comment

urlpatterns = [
    path("<int:game_id>/", all_comments, name="game_comments"),
    path("add-comments/", add_comment, name="add_game"),
]
