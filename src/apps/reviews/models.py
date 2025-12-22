from django.db import models
from django.conf import settings


class Game(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    release_date = models.DateField()    
    image = models.URLField(blank=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    SENTIMENT_CHOICES = [
        ("negative", "Негативный"),
        ("neutral", "Нейтральный"),
        ("positive", "Позитивный"),
    ]

    game = models.ForeignKey(Game, related_name="reviews", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.IntegerField()
    text = models.TextField()

    sentiment = models.CharField(
        max_length=10,
        choices=SENTIMENT_CHOICES,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} — {self.game}"
