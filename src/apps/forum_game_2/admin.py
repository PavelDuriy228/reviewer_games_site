# apps/forum/admin.py

from django.contrib import admin
from .models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at", "text")
    list_filter = ("created_at",)
