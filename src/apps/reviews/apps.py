from django.apps import AppConfig


class ReviewsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.reviews'  # Вот это должно быть именно так
    # или name = 'src.apps.core' если вы используете src как корень
    verbose_name = 'Reviews'
