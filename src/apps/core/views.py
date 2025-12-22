from django.shortcuts import render
from apps.reviews.models import Game
from apps.forum_game_2.models import Message

def index(request):
    games = Game.objects.all()
    messages = Message.objects.select_related("user").all()[:50]

    return render(request, "core/index.html", {
        "games": games,
        "messages": messages
    })
