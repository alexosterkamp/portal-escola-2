# /events/urls.py
from django.urls import path
from .views import EventsListView

app_name = "events"
urlpatterns = [
    path("", EventsListView.as_view(), name="list"),
]
