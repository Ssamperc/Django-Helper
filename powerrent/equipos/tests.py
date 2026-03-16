from django.test import TestCase
from decimal import Decimal
from datetime import date, timedelta
from .models import Categoria, Equipo


class CategoriaModelTest(TestCase):

    def setUp(self):
        self.categoria = Categoria.objects.create(
            nombre='Herramientas Eléctricas',
            descripcion='Taladros, sierras, etc.'
        )

    def test_categoria_str(self):
        self.assertEqual(str(self.categoria), 'Herramientas Eléctricas')

    def test_slug_auto_generado(self):
        self.assertEqual(self.categoria.slug, 'herramientas-electricas')


class EquipoModelTest(TestCase):

    def setUp(self):
        self.categoria = Categoria.objects.create(nombre='Herramientas')
        self.equipo = Equipo.objects.create(
            nombre='Taladro Bosch 500W',
            descripcion='Taladro percutor profesional',
            categoria=self.categoria,
            codigo_interno='TAL-001',
            precio_por_dia=Decimal('25000'),
            precio_por_semana=Decimal('150000'),
            precio_por_mes=Decimal('500000'),
        )

    def test_equipo_str(self):
        self.assertIn('TAL-001', str(self.equipo))

    def test_slug_auto_generado(self):
        self.assertIn('taladro', self.equipo.slug)

    def test_calcular_precio_diario(self):
        fecha_inicio = date.today()
        fecha_fin = fecha_inicio + timedelta(days=3)
        precio = self.equipo.calcular_precio(fecha_inicio, fecha_fin)
        self.assertEqual(precio, Decimal('75000'))

    def test_calcular_precio_semanal(self):
        fecha_inicio = date.today()
        fecha_fin = fecha_inicio + timedelta(days=7)
        precio = self.equipo.calcular_precio(fecha_inicio, fecha_fin)
        self.assertEqual(precio, Decimal('150000'))

    def test_calcular_precio_mensual(self):
        fecha_inicio = date.today()
        fecha_fin = fecha_inicio + timedelta(days=30)
        precio = self.equipo.calcular_precio(fecha_inicio, fecha_fin)
        self.assertEqual(precio, Decimal('500000'))

    def test_marcar_como_rentado(self):
        self.equipo.marcar_como_rentado()
        self.assertFalse(self.equipo.disponible)
        self.assertEqual(self.equipo.estado, Equipo.EstadoEquipo.RENTADO)

    def test_marcar_como_disponible(self):
        self.equipo.marcar_como_rentado()
        self.equipo.marcar_como_disponible()
        self.assertTrue(self.equipo.disponible)
        self.assertEqual(self.equipo.estado, Equipo.EstadoEquipo.DISPONIBLE)
