from django.contrib import admin
from .models import Pago


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = [
        'numero_transaccion', 'reserva', 'usuario', 'monto',
        'tipo_pago', 'metodo_pago', 'estado', 'created_at'
    ]
    list_filter = ['estado', 'tipo_pago', 'metodo_pago']
    search_fields = ['numero_transaccion', 'reserva__numero_reserva', 'usuario__username', 'usuario__email']
    readonly_fields = ['numero_transaccion', 'created_at', 'updated_at', 'procesado_at']
    ordering = ['-created_at']

    fieldsets = (
        ('Información del Pago', {
            'fields': ('numero_transaccion', 'reserva', 'usuario', 'monto', 'tipo_pago', 'metodo_pago', 'estado')
        }),
        ('Referencia Externa', {
            'fields': ('referencia_externa',),
            'classes': ('collapse',)
        }),
        ('Notas', {
            'fields': ('notas',)
        }),
        ('Auditoría', {
            'fields': ('created_at', 'updated_at', 'procesado_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['marcar_completado', 'marcar_reembolsado']

    def marcar_completado(self, request, queryset):
        for pago in queryset.filter(estado__in=[Pago.EstadoPago.PENDIENTE, Pago.EstadoPago.PROCESANDO]):
            pago.procesar_pago()
        self.message_user(request, 'Pagos marcados como completados.')
    marcar_completado.short_description = 'Marcar como completado'

    def marcar_reembolsado(self, request, queryset):
        count = 0
        for pago in queryset.filter(estado=Pago.EstadoPago.COMPLETADO):
            try:
                pago.reembolsar()
                count += 1
            except ValueError as e:
                self.message_user(request, str(e), level='error')
        self.message_user(request, f'{count} pagos reembolsados.')
    marcar_reembolsado.short_description = 'Reembolsar pagos'
