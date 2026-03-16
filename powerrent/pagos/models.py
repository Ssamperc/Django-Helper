from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal
import uuid
import random
import string


class Pago(models.Model):
    """Pago de una reserva"""

    class MetodoPago(models.TextChoices):
        EFECTIVO = 'efectivo', 'Efectivo'
        TARJETA_CREDITO = 'tarjeta_credito', 'Tarjeta de Crédito'
        TARJETA_DEBITO = 'tarjeta_debito', 'Tarjeta de Débito'
        TRANSFERENCIA = 'transferencia', 'Transferencia Bancaria'
        PAYPAL = 'paypal', 'PayPal'
        STRIPE = 'stripe', 'Stripe'

    class EstadoPago(models.TextChoices):
        PENDIENTE = 'pendiente', 'Pendiente'
        PROCESANDO = 'procesando', 'Procesando'
        COMPLETADO = 'completado', 'Completado'
        FALLIDO = 'fallido', 'Fallido'
        REEMBOLSADO = 'reembolsado', 'Reembolsado'

    class TipoPago(models.TextChoices):
        ALQUILER = 'alquiler', 'Pago de Alquiler'
        DEPOSITO = 'deposito', 'Depósito de Garantía'
        ADICIONAL = 'adicional', 'Cargo Adicional'
        REEMBOLSO = 'reembolso', 'Reembolso'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    numero_transaccion = models.CharField(
        max_length=50,
        unique=True,
        editable=False,
        verbose_name='Número de Transacción'
    )

    # Relaciones
    reserva = models.ForeignKey(
        'reservas.Reserva',
        on_delete=models.PROTECT,
        related_name='pagos',
        verbose_name='Reserva'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='pagos',
        verbose_name='Usuario'
    )

    # Información del pago
    monto = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Monto'
    )
    tipo_pago = models.CharField(
        max_length=20,
        choices=TipoPago.choices,
        default=TipoPago.ALQUILER,
        verbose_name='Tipo de Pago'
    )
    metodo_pago = models.CharField(
        max_length=20,
        choices=MetodoPago.choices,
        verbose_name='Método de Pago'
    )
    estado = models.CharField(
        max_length=20,
        choices=EstadoPago.choices,
        default=EstadoPago.PENDIENTE,
        verbose_name='Estado'
    )

    # Referencia externa (pasarela de pago)
    referencia_externa = models.CharField(
        max_length=200,
        blank=True,
        help_text="ID de transacción en la pasarela de pago",
        verbose_name='Referencia Externa'
    )

    # Notas
    notas = models.TextField(blank=True, verbose_name='Notas')

    # Auditoría
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    procesado_at = models.DateTimeField(null=True, blank=True, verbose_name='Procesado el')

    class Meta:
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['reserva', 'estado']),
            models.Index(fields=['usuario', 'estado']),
            models.Index(fields=['numero_transaccion']),
        ]

    def __str__(self):
        return f"Pago {self.numero_transaccion} - {self.get_tipo_pago_display()} ({self.monto})"

    def save(self, *args, **kwargs):
        if not self.numero_transaccion:
            self.numero_transaccion = 'TXN-' + ''.join(
                random.choices(string.ascii_uppercase + string.digits, k=12)
            )
        super().save(*args, **kwargs)

    def procesar_pago(self):
        """
        Procesa el pago (en una implementación real, llamaría a la pasarela)

        Returns:
            bool: True si el pago fue exitoso
        """
        from django.utils import timezone

        self.estado = self.EstadoPago.PROCESANDO
        self.save(update_fields=['estado'])

        # Aquí iría la integración con Stripe/PayPal
        # Por ahora simulamos un pago exitoso
        self.estado = self.EstadoPago.COMPLETADO
        self.procesado_at = timezone.now()
        self.save(update_fields=['estado', 'procesado_at'])

        return True

    def reembolsar(self, motivo=''):
        """
        Reembolsa el pago

        Args:
            motivo: Motivo del reembolso
        """
        if self.estado != self.EstadoPago.COMPLETADO:
            raise ValueError("Solo se pueden reembolsar pagos completados")

        self.estado = self.EstadoPago.REEMBOLSADO
        if motivo:
            self.notas += f"\nReembolso: {motivo}"
        self.save()

    @property
    def es_completado(self):
        return self.estado == self.EstadoPago.COMPLETADO

    @property
    def es_pendiente(self):
        return self.estado == self.EstadoPago.PENDIENTE
