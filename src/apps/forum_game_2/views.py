# apps/forum/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message

@login_required
def chat(request):
    if request.method == "POST":
        text = request.POST.get("text")

        if text and text.strip():
            Message.objects.create(
                user=request.user,
                text=text.strip()
            )
        return redirect("forum_chat")

    messages = Message.objects.select_related("user").all()[:100]
    return render(request, "forum_game_2/chat.html", {"messages": messages})
