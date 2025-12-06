from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.users'  # Вот это должно быть именно так
    # или name = 'src.apps.core' если вы используете src как корень
    verbose_name = 'Users'
