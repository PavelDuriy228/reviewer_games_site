from django import forms
from .models import Game

class AddGameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ["title", "description", "release_date", "image"]

        widgets = {
            "release_date": forms.DateInput(attrs={"type": "date"}),
        }
