# /events/views.py
from django.views.generic import TemplateView

class EventsListView(TemplateView):
    template_name = "events/list.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["breadcrumbs"] = [("Eventos", "")]
        return ctx
