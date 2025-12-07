from django.dispatch import receiver
from allauth.account.signals import user_signed_up
from allauth.socialaccount.models import SocialAccount
from django.contrib.auth.models import User
from .models import UserProfile


@receiver(user_signed_up)
def fill_profile(request, user, **kwargs):
    """
    Создаёт профиль и наполняет его данными, если вход через Google.
    """
    profile, created = UserProfile.objects.get_or_create(user=user)

    # Проверяем соцаккаунты
    social = SocialAccount.objects.filter(user=user).first()
    if social:
        data = social.extra_data
        profile.avatar = data.get("picture")
        user.first_name = data.get("given_name", "")
        user.last_name = data.get("family_name", "")
        user.save()

    profile.save()
