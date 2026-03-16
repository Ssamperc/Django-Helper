from django.views.generic import TemplateView
from equipos.models import Equipo, Categoria


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['equipos_destacados'] = Equipo.objects.filter(
            activo=True, disponible=True
        ).select_related('categoria')[:6]
        context['categorias'] = Categoria.objects.filter(activo=True)[:8]
        return context


class SobreNosotrosView(TemplateView):
    template_name = 'sobre_nosotros.html'
