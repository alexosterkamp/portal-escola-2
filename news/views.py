<<<<<<< HEAD
# /news/views.py
from django.views.generic import TemplateView

class NewsListView(TemplateView):
    template_name = "news/list.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["breadcrumbs"] = [("Notícias", "")]
        return ctx
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> 28da568 (versão 2)
