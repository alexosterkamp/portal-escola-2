from django.shortcuts import render
from news.models import News

def landing_page(request):
    news = News.objects.filter(is_active=True).order_by("-published_at")[:3]
    return render(request, "landing/landing.html", {"news": news})