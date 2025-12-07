from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Game, Review


def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    reviews = game.reviews.all()
    return render(request, "reviews/game_detail.html", {"game": game, "reviews": reviews})


@login_required
def add_review(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    if request.method == "POST":
        rating = int(request.POST.get("rating"))
        text = request.POST.get("text")
        Review.objects.create(game=game, user=request.user, rating=rating, text=text)
        return redirect("game_detail", game_id=game_id)

    return render(request, "reviews/add_review.html", {"game": game})
