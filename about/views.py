<<<<<<< HEAD
# /about/views.py
from django.views.generic import TemplateView

class AboutPageView(TemplateView):
    template_name = "about/page.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["breadcrumbs"] = [("Sobre", "")]
        return ctx
=======
from django.shortcuts import render


def index(request):
    """
    View para a página "Sobre a Escola"
    """
    context = {
        'page_title': 'Sobre a Escola',
        'meta_description': 'Conheça a Escola do Legislativo Deputado Lício Mauro da Silveira - ALESC',
    }
    return render(request, 'about/index.html', context)
>>>>>>> 28da568 (versão 2)
