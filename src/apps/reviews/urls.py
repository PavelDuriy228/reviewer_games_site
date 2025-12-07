from django.urls import path
from .views import game_detail, add_review

urlpatterns = [
    path("<int:game_id>/", game_detail, name="game_detail"),
    path("<int:game_id>/add-review/", add_review, name="add_review"),
]
