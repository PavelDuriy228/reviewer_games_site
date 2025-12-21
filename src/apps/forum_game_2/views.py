from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from apps.reviews.models import Game
from .models import Comment
from django.shortcuts import render

@login_required
def add_comment(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    if request.method == "POST":        
        comment = request.POST.get("text")
        Comment.objects.create(game=game, user=request.user, message = comment)
        return redirect("game_detail", game_id=game_id)
    
    games = Game.objects.all()
    return render(request, "core/index.html", {"games": games})

def all_comments(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    comments = game.comments.all()
    return comments

