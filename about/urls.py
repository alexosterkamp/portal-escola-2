<<<<<<< HEAD
# /about/urls.py
from django.urls import path
from .views import AboutPageView

app_name = "about"
urlpatterns = [
    path("", AboutPageView.as_view(), name="page"),
=======
from django.urls import path
from . import views

app_name = 'about'

urlpatterns = [
    path('', views.index, name='index'),
>>>>>>> 28da568 (versão 2)
]
