from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Game, Review
from django.shortcuts import render, redirect
from .forms import AddGameForm
from .models import Game
from .sentiment import analyze_sentiment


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

        sentiment = analyze_sentiment(text)

        Review.objects.create(
            game=game,
            user=request.user,
            rating=rating,
            text=text,
            sentiment=sentiment
        )

        return redirect("game_detail", game_id=game_id)

    return render(request, "reviews/add_review.html", {"game": game})



DEFAULT_ICON = "/static/header.jpg"

@login_required
def add_game(request):
    if request.method == "POST":
        form = AddGameForm(request.POST)
        if form.is_valid():
            game = form.save(commit=False)

            # # Проверка ссылки на иконку
            # if not game.iamge or not is_valid_image_url(game.image):
            #     game.image = DEFAULT_ICON  # дефолт

            game.save()
            return redirect("index")  # главная

    else:
        form = AddGameForm()

    return render(request, "reviews/add_game.html", {"form": form})