from django.test import TestCase
from decimal import Decimal
from datetime import date, timedelta
from usuarios.models import Usuario
from equipos.models import Categoria, Equipo
from reservas.models import Reserva
from .models import Pago
from .services import PagoService


class PagoModelTest(TestCase):

    def setUp(self):
        self.cliente = Usuario.objects.create_user(
            username='cliente1',
            email='cliente@test.com',
            password='testpass123',
            tipo_usuario=Usuario.TipoUsuario.CLIENTE
        )
        self.categoria = Categoria.objects.create(nombre='Herramientas')
        self.equipo = Equipo.objects.create(
            nombre='Taladro Pro',
            descripcion='Taladro profesional',
            categoria=self.categoria,
            codigo_interno='TAL-001',
            precio_por_dia=Decimal('25000'),
            deposito_garantia=Decimal('50000'),
        )
        self.reserva = Reserva.objects.create(
            cliente=self.cliente,
            equipo=self.equipo,
            fecha_inicio=date.today() + timedelta(days=1),
            fecha_fin=date.today() + timedelta(days=4),
            costo_alquiler=Decimal('75000'),
        )

    def test_crear_pago(self):
        pago = Pago.objects.create(
            reserva=self.reserva,
            usuario=self.cliente,
            monto=Decimal('75000'),
            tipo_pago=Pago.TipoPago.ALQUILER,
            metodo_pago=Pago.MetodoPago.EFECTIVO,
        )
        self.assertIsNotNone(pago.numero_transaccion)
        self.assertTrue(pago.numero_transaccion.startswith('TXN-'))
        self.assertEqual(pago.estado, Pago.EstadoPago.PENDIENTE)

    def test_procesar_pago(self):
        pago = Pago.objects.create(
            reserva=self.reserva,
            usuario=self.cliente,
            monto=Decimal('75000'),
            tipo_pago=Pago.TipoPago.ALQUILER,
            metodo_pago=Pago.MetodoPago.EFECTIVO,
        )
        resultado = pago.procesar_pago()
        self.assertTrue(resultado)
        self.assertEqual(pago.estado, Pago.EstadoPago.COMPLETADO)
        self.assertIsNotNone(pago.procesado_at)

    def test_reembolsar_pago(self):
        pago = Pago.objects.create(
            reserva=self.reserva,
            usuario=self.cliente,
            monto=Decimal('75000'),
            tipo_pago=Pago.TipoPago.ALQUILER,
            metodo_pago=Pago.MetodoPago.EFECTIVO,
        )
        pago.procesar_pago()
        pago.reembolsar(motivo='Cancelación del cliente')
        self.assertEqual(pago.estado, Pago.EstadoPago.REEMBOLSADO)
