from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Equipo, Categoria
from .filters import EquipoFilter
from .services import EquipoService


class ListaEquiposView(ListView):
    model = Equipo
    template_name = 'equipos/lista.html'
    context_object_name = 'equipos'
    paginate_by = 12

    def get_queryset(self):
        queryset = Equipo.objects.filter(
            activo=True
        ).select_related('categoria').prefetch_related('imagenes')
        self.filtro = EquipoFilter(self.request.GET, queryset=queryset)
        return self.filtro.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filtro'] = self.filtro
        context['categorias'] = Categoria.objects.filter(activo=True)
        return context


class DetalleEquipoView(DetailView):
    model = Equipo
    template_name = 'equipos/detalle.html'
    context_object_name = 'equipo'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Equipo.objects.filter(activo=True).select_related('categoria').prefetch_related('imagenes')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['equipos_relacionados'] = Equipo.objects.filter(
            categoria=self.object.categoria,
            activo=True,
            disponible=True
        ).exclude(pk=self.object.pk)[:4]
        return context


class EquiposPorCategoriaView(ListView):
    model = Equipo
    template_name = 'equipos/por_categoria.html'
    context_object_name = 'equipos'
    paginate_by = 12

    def get_queryset(self):
        self.categoria = Categoria.objects.get(slug=self.kwargs['slug'], activo=True)
        return Equipo.objects.filter(
            categoria=self.categoria,
            activo=True
        ).select_related('categoria')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categoria'] = self.categoria
        context['categorias'] = Categoria.objects.filter(activo=True)
        return context
