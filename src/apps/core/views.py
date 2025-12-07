from django.shortcuts import render
from apps.reviews.models import Game


def index(request):
    games = Game.objects.all()
    return render(request, "core/index.html", {"games": games})
