# /about/views.py
from django.views.generic import TemplateView

class AboutPageView(TemplateView):
    template_name = "about/page.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["breadcrumbs"] = [("Sobre", "")]
        return ctx
